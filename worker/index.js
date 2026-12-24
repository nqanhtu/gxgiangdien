// Chỉ phát ảnh thật ở /anh/ từ R2. Mọi trang khác là tệp tĩnh, không đi qua đây.
export default {
  async fetch(request, env, ctx) {
    const { origin, pathname } = new URL(request.url);
    const key = /^\/anh\/([\w-]+\.webp)$/.exec(pathname)?.[1];
    if (!key || !['GET', 'HEAD'].includes(request.method)) return env.ASSETS.fetch(request);

    const cached = await caches.default.match(new Request(origin + pathname, request));
    if (cached) return cached;
    const photo = await env.ANH.get(key);
    if (!photo) return env.ASSETS.fetch(request);

    const response = new Response(photo.body, {
      headers: {
        'Content-Type': 'image/webp',
        'Content-Length': String(photo.size),
        // Tên tệp có mã theo nội dung, đổi ảnh là đổi tên, nên máy người xem giữ được lâu
        'Cache-Control': 'public, max-age=31536000, immutable',
        ETag: photo.httpEtag,
        'X-Robots-Tag': 'noindex',
        'X-Content-Type-Options': 'nosniff',
      },
    });
    if (request.method === 'GET') ctx.waitUntil(caches.default.put(origin + pathname, response.clone()));
    return response;
  },
};
