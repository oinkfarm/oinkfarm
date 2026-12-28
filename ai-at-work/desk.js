/* A simulation over authored examples. No model, network, persistent storage, customer input or system access. */
const Workshop = (() => {
  function next(current, ticket, book, state) {
    if (!ticket || !book || !['OPEN','DONE'].includes(state)) return 'REVIEW';
    if (!current) return state === 'OPEN' ? 'START' : 'REVIEW';
    if (current.book !== book) return 'REVIEW';
    if (current.state === state) return 'SKIP';
    return state === 'DONE' ? 'FINISH' : 'REVIEW';
  }
  function play(events, confirmClosures) {
    const ledger = new Map();
    const counts = {wrong:0, missed:0, checks:0, started:0, finished:0, exceptions:0, confirmations:0};
    const rows = events.map((row,i) => {
      const {ticket,book,state}=row;
      const previous = ledger.get(ticket);
      const proposal = next(previous,ticket,book,state);
      let action=proposal;
      if (proposal === 'REVIEW') {
        counts.exceptions++;
        counts.checks++;
      } else if (confirmClosures && proposal === 'FINISH') {
        counts.confirmations++;
        counts.checks++;
        if (row.confirm!==true) action='HOLD';
      }
      if (action === 'START' || action === 'FINISH') ledger.set(ticket,{book,state});
      if (action === 'START') counts.started++;
      if (action === 'FINISH') counts.finished++;
      // The reference labels are only used to score decisions after routing.
      if (action === 'FINISH' && row.expected!=='FINISH') counts.wrong++;
      if (action !== 'FINISH' && row.expected==='FINISH') counts.missed++;
      return {step:i+1, previous, proposal, action, stateAfter:ledger.get(ticket)?.state || ''};
    });
    return {counts,rows};
  }
  return {next,play};
})();
if (typeof module!=='undefined' && module.exports) module.exports=Workshop;
