// Run with node --test ai-at-work/check.test.cjs from the repository root.
const test = require('node:test');
const assert = require('node:assert/strict');
const desk = require('./desk.js');
const messages = require('./messages.json');
const { estimate, ratioLabel } = require('./pilot.js');
const trial = require('./example.json');

test('Closing the wrong job early can disappear in the total', () => {
  const { counts, rows } = desk.play(messages, false);
  assert.deepEqual([counts.started, counts.finished, counts.wrong, counts.missed, counts.checks], [2,2,1,1,4]);
  assert.equal(rows[5].action, 'FINISH');
  assert.equal(rows[7].action, 'SKIP');
});

test('Asking on all three proposed closures corrects those two decisions', () => {
  const { counts, rows } = desk.play(messages, true);
  assert.deepEqual([counts.finished,counts.checks,counts.confirmations,counts.wrong,counts.missed], [2,7,3,0,0]);
  assert.deepEqual(rows.map(r => r.action), messages.map(m => m.expected));
  assert.equal(rows[5].stateAfter, 'OPEN');
  assert.equal(rows[7].stateAfter, 'DONE');
});

test('Changing the answer key affects scoring and leaves routing unchanged', () => {
  const flipped = messages.map(m => ({...m,expected:'FINISH'}));
  for (const review of [false,true]) {
    const run = desk.play(messages, review);
    const changed = desk.play(flipped, review);
    assert.deepEqual(run.rows,changed.rows);
    assert.notEqual(run.counts.missed,changed.counts.missed);
  }
});

test('Missing confirmation, missing ticket and mismatched copy each stay open for a person', () => {
  const row = {...messages[7],confirm:undefined};
  assert.equal(desk.play([messages[0], row], true).rows[1].action,'HOLD');
  for (const faulty of [{ticket:''},{book:'V99'},{state:'UNKNOWN'}]) {
    assert.equal(desk.play([messages[0], {...row,...faulty}], true).rows[1].action,'REVIEW');
  }
});

test('At twice the rate, the value still depends on what happens to saved time', () => {
  const a = estimate(trial), b = estimate({...trial,reuse:0});
  assert.equal(a.rate,'2');
  assert.equal(a.rate,b.rate);
  assert.deepEqual([a.hours,a.used,a.net,a.decision],[10,10,115,'Try a larger sample']);
  assert.deepEqual([b.hours,b.used,b.net,b.decision],[10,0,-185,'Revise the test']);
  assert.equal(estimate({...trial,afterLoss:115}).decision,'Revise the test');
});

test('Outstanding cases, unsafe actions and a broken comparison stop the decision', () => {
  for (const change of [{testWait:1},{testWrong:1},{testMiss:1},{safe:false},{matched:false},{baseWrong:20}]) {
    assert.equal(estimate({...trial,...change}).decision,'Hold the decision');
  }
  assert.equal(estimate({...trial,matched:false}).net,null);
  assert.equal(estimate({...trial,testWait:1}).net,null);
  assert.equal(estimate({...trial,testWrong:21}).error,'counts');
  assert.equal(ratioLabel(1,0),'–');
});
