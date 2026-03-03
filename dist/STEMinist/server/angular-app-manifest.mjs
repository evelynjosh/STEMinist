
export default {
  bootstrap: () => import('./main.server.mjs').then(m => m.default),
  inlineCriticalCss: false,
  baseHref: '/',
  locale: undefined,
  routes: [
  {
    "renderMode": 2,
    "redirectTo": "/chat",
    "route": "/"
  },
  {
    "renderMode": 2,
    "route": "/login"
  },
  {
    "renderMode": 2,
    "route": "/chat"
  },
  {
    "renderMode": 2,
    "redirectTo": "/chat",
    "route": "/**"
  }
],
  entryPointToBrowserMapping: undefined,
  assets: {
    'index.csr.html': {size: 389, hash: 'adbc3d72754591d9abad99feaa7d8f1dc8d6af4c245cc7e0d2955037e73b939a', text: () => import('./assets-chunks/index_csr_html.mjs').then(m => m.default)},
    'index.server.html': {size: 929, hash: '749dd499fa8b7d021179b106e31901a5642176ec204ca73f3f2b8146ed9a55b9', text: () => import('./assets-chunks/index_server_html.mjs').then(m => m.default)},
    'login/index.html': {size: 4942, hash: 'd5cf6fdb3b40f66611856e91a3f9b137f742d9c2660b9af6fd5f094d0b72f192', text: () => import('./assets-chunks/login_index_html.mjs').then(m => m.default)},
    'chat/index.html': {size: 240, hash: 'db096474d521163c4f5fb7d700305222bcea1012b38583442ad232da75e59192', text: () => import('./assets-chunks/chat_index_html.mjs').then(m => m.default)}
  },
};
