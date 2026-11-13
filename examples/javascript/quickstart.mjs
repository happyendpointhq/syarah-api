// Syarah API quickstart. Node 18+ (built-in fetch), no dependencies.
//   RAPIDAPI_KEY=... node quickstart.mjs 4 695
// The arguments are a make_id and a model_id (Toyota is 4, Camry is 695; see /makes and /models).

const HOST = 'syarah.p.rapidapi.com';

async function get(path, params = {}) {
  const url = new URL(`https://${HOST}${path}`);
  for (const [key, value] of Object.entries(params)) {
    if (value != null) url.searchParams.set(key, value);
  }
  const res = await fetch(url, {
    headers: { 'x-rapidapi-host': HOST, 'x-rapidapi-key': process.env.RAPIDAPI_KEY },
  });
  if (!res.ok) throw new Error(`Syarah API ${res.status}: ${await res.text()}`);
  return (await res.json()).data;
}

const [makeId = '4', modelId = '695'] = process.argv.slice(2);

const { title, products } = await get('/search', {
  make_id: makeId,
  model_id: modelId,
  condition_id: 0,
  sort: 'price_asc',
  page_size: 20,
});
console.log(title);
for (const car of products) {
  // g4_data_layer has the same car as plain values; names can carry trailing spaces.
  const g = car.g4_data_layer;
  console.log(
    `${g.post_price.toLocaleString('en-US').padStart(9)} SAR  ${g.post_year} ${g.post_ext.trim().padEnd(12)} ` +
      `${g.post_mileage.padStart(8)} km  ${g.post_city}`
  );
}
