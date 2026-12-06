const proto = location.protocol === 'https:' ? 'wss:' : 'ws:';
const ws = new WebSocket(proto + '//' + location.host + '/ws');
const fired = new Set();
let cur = null, flag = null;

ws.onopen = () => ws.send(JSON.stringify({type:'startGame'}));

ws.onmessage = (e) => {
  const m = JSON.parse(e.data);

  if (m.type === 'gameUpdate') {
    const s = typeof m.state === 'string' ? JSON.parse(m.state) : m.state;
    cur = s;
    for (const z of s.lizards) {
      // fire once per lizard, only inside the clean part of the hit window
      if (z.active && z.position >= 0.90 && z.position <= 0.96 && !fired.has(z.id)) {
        fired.add(z.id);
        ws.send(JSON.stringify({type:'keyPress', lane: z.lane, time: Date.now()}));
      }
    }
  }

  if (m.type === 'win') {
    // flag arrives JSON-escaped: \u0026 is '&'
    flag = (typeof m.flag === 'string') ? m.flag : e.data.match(/TUCTF\{.*?\}/)[0];
    console.log('%cFLAG: ' + flag, 'font-size:20px;color:lime');
    ws.send(JSON.stringify({type:'stopGame'}));
    ws.close();
  }
};

// watch progress
const t = setInterval(() => {
  if (!cur) return;
  console.log('score', cur.score, 'combo', cur.combo, 'x' + cur.multiplier);
  if (flag) clearInterval(t);
}, 2000);