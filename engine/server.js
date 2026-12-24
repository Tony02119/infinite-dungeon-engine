// tiny static server so the page can fetch the JSON data
const http = require('http'), fs = require('fs'), path = require('path');
const T = { '.json': 'application/json', '.js': 'text/javascript', '.html': 'text/html', '.woff2': 'font/woff2', '.png': 'image/png', '.jpg': 'image/jpeg' };
module.exports = (root, port) => http.createServer((q, r) => {
  const f = path.join(root, decodeURIComponent(q.url.split('?')[0]));
  fs.readFile(f, (e, d) => { if (e) { r.statusCode = 404; return r.end(); } r.setHeader('Content-Type', T[path.extname(f)] || 'application/octet-stream'); r.end(d); });
}).listen(port);
