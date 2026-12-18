// Bronte visualiser: edits the customer's photo so only the windows and front door change.
// Needs OPENAI_API_KEY set on the Vercel project. Optional OPENAI_IMAGE_MODEL (default gpt-image-1).
const hits = new Map();
const FRAMES = ["White","Cream White","Agate Grey","Anthracite Grey","Black Ash","Chartwell Green","Slate Grey","Golden Oak","Irish Oak","Rosewood","Moondust Grey","Pebble Grey"];
const DOORS = ["Anthracite Grey","Black","Chartwell Green","Duck Egg Blue","Red","White","Racing Green","Golden Oak"];
const STYLES = { "Keep my style": "", "Georgian bars": " Add slim white-lined Georgian glazing bars to each window in the same frame colour.", "Flush sash": " Make every window a flush sash casement, where the opening part sits flat in the outer frame like traditional timber." };

module.exports = async (req, res) => {
  res.setHeader("Cache-Control", "no-store");
  if (req.method !== "POST") return res.status(405).json({ error: "Use POST." });
  if (!process.env.OPENAI_API_KEY) return res.status(503).json({ error: "The visualiser is being set up. Send your photo on WhatsApp and we will do it for you." });
  const ip = (req.headers["x-forwarded-for"] || "").split(",")[0] || "x", now = Date.now();
  const list = (hits.get(ip) || []).filter(t => now - t < 3600e3);
  if (list.length >= 6) return res.status(429).json({ error: "That is the limit for this hour. Send your photo on WhatsApp and we will make more designs for you." });
  list.push(now); hits.set(ip, list);
  try {
    let body = req.body; if (typeof body === "string") body = JSON.parse(body);
    const { image, frame, door, style } = body || {};
    const m = /^data:image\/(jpeg|png|webp);base64,(.+)$/.exec(image || "");
    if (!m) return res.status(400).json({ error: "Please choose a photo of your house." });
    const buf = Buffer.from(m[2], "base64");
    if (buf.length > 6e6) return res.status(413).json({ error: "That photo is too large. Try a smaller one." });
    const f = FRAMES.includes(frame) ? frame : "Anthracite Grey", d = DOORS.includes(door) ? door : "Anthracite Grey", s = STYLES[style] ?? "";
    const prompt = `Photo edit of a real UK house. Replace every window frame with a new modern uPVC casement window frame in ${f} (Eurocell colour), with clean new double glazing and slim sightlines.${s} Replace the front door with a new composite front door in ${d}, with a chrome handle and letter plate. Keep everything else in the photo exactly as it is: the same brickwork or stone, roof, gutters, garden, cars, sky, light, shadows, camera angle and framing. Do not add or remove windows, do not change their size or position, do not change the house shape. Photorealistic, natural daylight.`;
    // Optional settings are dropped one by one if the chosen model rejects them.
    const extra = { size: "auto", quality: "medium", input_fidelity: "high" };
    let r, j;
    for (let tries = 0; tries < 4; tries++) {
      const fd = new FormData();
      fd.append("model", process.env.OPENAI_IMAGE_MODEL || "gpt-image-2");
      fd.append("prompt", prompt);
      fd.append("image", new Blob([buf], { type: "image/" + m[1] }), "house." + (m[1] === "jpeg" ? "jpg" : m[1]));
      for (const k in extra) fd.append(k, extra[k]);
      r = await fetch("https://api.openai.com/v1/images/edits", { method: "POST", headers: { Authorization: "Bearer " + process.env.OPENAI_API_KEY }, body: fd });
      j = await r.json();
      const p = j && j.error && j.error.param;
      if (r.status === 400 && p && p in extra) { console.warn("dropping", p); delete extra[p]; continue; }
      break;
    }
    if (!r.ok || !j.data || !j.data[0]) { console.error("openai", r.status, JSON.stringify(j).slice(0, 400)); return res.status(502).json({ error: "Sorry, that did not work. Try another photo, or send it to us on WhatsApp." }); }
    const out = j.data[0].b64_json ? "data:image/png;base64," + j.data[0].b64_json : j.data[0].url;
    return res.status(200).json({ image: out });
  } catch (e) { console.error(e); return res.status(500).json({ error: "Sorry, something went wrong. Try again, or send your photo on WhatsApp." }); }
};
module.exports.config = { maxDuration: 60, api: { bodyParser: { sizeLimit: "8mb" } } };
