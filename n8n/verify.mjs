import assert from 'node:assert/strict';
import { readFileSync, readdirSync } from 'node:fs';

const workflowDir = new URL('./workflows/', import.meta.url);
const load = path => JSON.parse(readFileSync(path, 'utf8'));
const filenames = readdirSync(workflowDir).filter(name => name.endsWith('.json')).sort();
assert.deepEqual(filenames, [
  '01-approved-dote-rep.json', '02-unapproved-dote-draft.json', '03-backstage-queue.json'
]);
const workflows = filenames.map(file => load(new URL(file, workflowDir)));
const modelURL = 'https://gateway.invalid/v1/chat/completions';
const nodeCounts = [5, 5, 9];
for (const [i, w] of workflows.entries()) {
  assert.equal(w.active, false);
  assert.equal(w.settings.availableInMCP, false);
  assert.equal(w.id, undefined);
  assert.equal(w.pinData, undefined);
  assert.equal(w.staticData, undefined);
  assert.equal(w.nodes.length, nodeCounts[i]);
  assert.equal(w.nodes[0].type, 'n8n-nodes-base.manualTrigger');
  assert.equal(new Set(w.nodes.map(n => n.id)).size, w.nodes.length);
  assert.equal(new Set(w.nodes.map(n => n.name)).size, w.nodes.length);
  assert.equal(Object.keys(w.connections).length, w.nodes.length - 1);
  for (const [i, node] of w.nodes.entries()) {
    assert.equal(node.credentials, undefined);
    const next = w.nodes[i + 1];
    const edge = next ? { main: [[{ node: next.name, type: 'main', index: 0 }]] } : undefined;
    assert.deepEqual(w.connections[node.name], edge, node.name);
  }
  assert.equal(w.nodeGroups.length, 2);
  for (const group of w.nodeGroups) {
    assert.ok(group.nodeIds.length && group.nodeIds.every(id => w.nodes.some(n => n.id === id)));
  }
  const http = w.nodes.filter(n => n.type === 'n8n-nodes-base.httpRequest');
  assert.equal(http.length, 1);
  assert.equal(http[0].parameters.url, modelURL);
  assert.equal(http[0].parameters.genericAuthType, 'httpTemplatedCustomAuth');
  assert.equal(http[0].parameters.method, 'POST');
  assert.equal(http[0].parameters.jsonBody, '={{ $json.request }}');
}
console.log('PASS: three inactive manual graphs, 19 nodes, 16 connections and six canvas groups');

// Run the saved Code nodes with just the n8n item helpers these drafts use.
// Network calls and database operations are outside this check.
function runCode(workflow, name, rows, prior = {}) {
  const node = workflow.nodes.find(n => n.name === name);
  assert.equal(node.type, 'n8n-nodes-base.code');
  const items = values => {
    const wrapped = values.map(json => ({ json }));
    return { all: () => wrapped, first: () => wrapped[0] };
  };
  const code = new Function('$input', '$', node.parameters.jsCode);
  return code(items(rows), key => items(prior[key])).map(item => item.json);
}
function fixture(w) {
  const assignments = w.nodes.find(n => n.type === 'n8n-nodes-base.set').parameters.assignments.assignments;
  return Object.fromEntries(assignments.map(({ name, value }) => [name, value]));
}
const reply = content => ({ choices: [{ message: { content } }] });
const [rep, draft, queue] = workflows;
const repSource = fixture(rep);
const authorize = input => runCode(rep, 'Authorize and isolate Rep context', [input]);
const [authorized] = authorize(repSource);
assert.equal(authorized.request.model, 'qwen3.5:9b');
assert.equal(authorized.doteVersion, repSource.dote.version);
assert.throws(() => authorize({ ...repSource, permission: { ...repSource.permission, approvedVersion: 'v0' } }), /Authorization failed/);
assert.throws(() => authorize({ ...repSource, permission: { ...repSource.permission, purpose: 'publish' } }), /Authorization failed/);
assert.throws(() => authorize({ ...repSource, permission: { ...repSource.permission, audience: 'public' } }), /Authorization failed/);
const [result] = runCode(rep, 'Reviewable Rep output', [reply('Fictional review text.')],
  { 'Authorize and isolate Rep context': [authorized] });
assert.equal(result.status, 'draft_for_review');
assert.equal(result.externalActionTaken, false);
assert.equal(result.doteId, repSource.dote.id);
console.log('PASS: 01 binds a private task to its approved source version and blocks three permission mismatches');

const input = fixture(draft);
const requestDraft = data => runCode(draft, 'Limit draft request', [data]);
assert.equal(requestDraft(input)[0].request.model, 'qwen3.5:9b');
assert.throws(() => requestDraft({ ...input, draftRequested: false }), /explicitly requested/);
assert.throws(() => requestDraft({ ...input, synthetic: false }), /explicitly requested/);
const fields = repSource.dote.fields;
const preview = message => runCode(draft, 'Unapproved Dote preview', [reply(message)])[0];
const proposal = preview(JSON.stringify(fields));
assert.deepEqual(proposal.fields, fields);
assert.equal(proposal.status, 'unapproved_draft');
for (const flag of ['approved', 'saveAllowed', 'representativeUseAllowed']) assert.equal(proposal[flag], false);
assert.throws(() => preview('{}'), /Malformed five-part draft/);
assert.throws(() => preview('plain text'), /not valid JSON/);
console.log('PASS: 02 requires a requested synthetic draft, validates five fields and withholds saving and Rep use');

const getQueued = queue.nodes.find(n => n.name === 'Get queued demo conversations').parameters;
assert.equal(getQueued.limit, 5);
assert.deepEqual(getQueued.filters.conditions.map(f => [f.keyName, f.condition, f.keyValue]),
  [['processing_status', 'eq', 'queued'], ['demo_only', 'eq', 'true']]);
const base = { id: 'fixture-03', demo_only: true, processing_status: 'queued',
  original_transcript: [{ role: 'user', message: 'I made a game.' }] };
const prepared = runCode(queue, 'Prepare Qwen prompt', [base, { ...base, demo_only: false },
  { ...base, processing_status: 'received' }]);
assert.equal(prepared.length, 1);
assert.equal(prepared[0].conversation_id, base.id);
assert.ok(prepared[0].request.messages[1].content.includes('0 [user] I made a game.'));
const note = { kind: 'observation', body: 'The speaker made a game.', suggested_field: 'Do', source_turn_indices: [0] };
const extraction = notes => reply(JSON.stringify({ fields: { Do: 'I made a game.' }, notes }));
const validate = modelReply => runCode(queue, 'Validate incomplete Dote', [modelReply],
  { 'Prepare Qwen prompt': prepared });
const [record] = validate(extraction([note]));
assert.equal(record.status, 'unapproved');
assert.equal(record.fields.Show, null);
assert.equal(record.version, 1);
assert.throws(() => validate(extraction([])), /No source-backed notes/);
assert.throws(() => validate(reply('broken')), /Invalid model JSON/);
const [expanded] = runCode(queue, 'Expand source-linked notes', [record],
  { 'Validate incomplete Dote': [record] });
assert.deepEqual(expanded.source_turn_indices, [0]);
assert.equal(expanded.review_status, 'candidate');
assert.equal(expanded.conversation_id, base.id);
const dbNodes = queue.nodes.filter(n => n.type === 'n8n-nodes-base.supabase').map(n => n.parameters);
assert.deepEqual(dbNodes.map(n => [n.operation, n.tableId]), [
  ['getAll', 'backstage_conversations'], ['create', 'backstage_dote_drafts'],
  ['create', 'backstage_notes'], ['update', 'backstage_conversations']
]);
assert.deepEqual(dbNodes[3].fieldsUi.fieldValues, [{ fieldId: 'processing_status', fieldValue: 'review_needed' }]);
console.log('PASS: 03 selects queued demos, builds an indexed prompt and prepares an unapproved draft and candidate notes');

if (process.argv[2]) {
  // The server adds instance IDs, timestamps and version metadata during import.
  const restored = load(process.argv[2]);
  assert.equal(restored.length, workflows.length);
  for (const source of workflows) {
    const actual = restored.find(w => w.name === source.name);
    assert.ok(actual, source.name);
    assert.equal(actual.active, false);
    assert.equal(actual.activeVersionId ?? null, null);
    assert.equal(actual.description, source.description);
    for (const [k, v] of Object.entries(source.settings)) assert.deepEqual(actual.settings[k], v, k);
    assert.deepEqual(actual.nodes, source.nodes);
    assert.deepEqual(actual.connections, source.connections);
    assert.deepEqual(actual.nodeGroups, source.nodeGroups);
  }
  console.log('PASS: clean n8n import and re-export preserved all three inactive definitions');
}
