# Prompt Google Flow – Toyota Veloz Cross trên cầu vượt hình mỏ neo giữa đồng lúa

## Ảnh tham chiếu nên đưa vào Flow (Ingredients)

| Vai trò | File trong `Ref/` |
|---|---|
| Xe – 3/4 trước | `1794467768619_..._29d372852d3be7ea7947cf51ef300add.jpg` |
| Xe – hông | `1794467768646_..._ce5641155a00bb8048b8e1eac53ab016.jpg` |
| Xe – 3/4 sau (dùng cho Prompt 3) | `1794467768633_..._2320b3e84bc4e26b168de883c587c9db.jpg` |
| Cung đường – flycam toàn cảnh, có núi | `1794464350359_..._10fca4edb2b880af036c88657daefc69.jpg` |
| Cung đường – flycam từ đầu cầu | `1794464350413_..._475cea6a518ce862cdbb8b9901c07bed.jpg` |

Mỗi lần tạo chỉ nên dùng 2–3 ảnh xe + 1 ảnh đường. Không dùng ảnh nội thất. Ảnh xe chụp ở đại lý (cờ dây, xe khác), nên prompt nào cũng có câu dặn bỏ hết bối cảnh đó.

---

## Prompt 1: Ảnh chính, flycam nhìn từ trên cao (tỉ lệ 9:16)

```
Ultra-realistic aerial drone photograph, vertical 9:16, high-end automotive commercial style.

A pearl-white Toyota Veloz Cross 7-seat crossover MPV, identical to the car in the reference photos, drives along the sweeping right-hand curved ramp of a distinctive anchor-shaped bridge interchange in the Mekong Delta countryside of southern Vietnam. The drone hovers about 30 meters high, slightly behind and to the side of the car, so the car is clearly readable in the lower third of the frame while the whole interchange unfolds ahead of it.

Car details (must match the reference): large black trapezoidal front grille with 3D hexagonal mesh and a chrome Toyota emblem, slim LED headlights linked by a thin chrome strip, vertical black fog-lamp blades with chrome trim, silver front skid plate, black window pillars giving a floating-roof look, dark roof rails, black lower body cladding, two-tone machined 17-inch alloy wheels. Use the car references only for the car's design; do not include the showroom, bunting flags, banners or any other cars from those photos.

The road (must match the road reference): a straight elevated bridge of fresh black asphalt with a solid yellow center line and white dashed lane markings, light-grey concrete parapets with a terracotta-red trim line and slender white street lamps at regular intervals. It crosses a tree-lined canal, then reaches a T-junction with a triangular brick-red median island and splits into two symmetrical horseshoe-shaped ramps that curve back down to field level, each ramp enclosing a lush rice paddy, together forming an anchor or trident shape when seen from above.

Surroundings: endless geometric emerald-green rice fields with fine furrow lines, tree lines along the canals, a few small farmhouses with blue metal roofs, a hazy blue-violet mountain range on the horizon, bright blue sky with puffy white cumulus clouds.

Light and mood: warm late-afternoon sunlight from the side, long soft shadows, the car casting a crisp shadow on the asphalt, slight motion blur on the wheels, the road otherwise empty. Sharp details, natural vivid colors, clean and premium, photorealistic, 8K.
```

---

## Prompt 2: Camera thấp, bám theo xe trên cầu, nhìn 3/4 trước (tỉ lệ 16:9)

```
Ultra-realistic low-angle tracking shot, horizontal 16:9, premium car commercial photography, 35mm lens, camera at headlight height.

A pearl-white Toyota Veloz Cross, identical to the reference car (large black hexagonal-mesh trapezoidal grille, slim LED headlights with daytime running lights on, thin chrome strip above the grille, vertical chrome-trimmed fog-lamp blades, silver skid plate, black floating-roof pillars, two-tone 17-inch alloy wheels), drives toward the camera in a front three-quarter view on a newly built elevated countryside bridge in the Mekong Delta, Vietnam. Use the car references only for the car's design; no showroom, flags or other cars.

The bridge has fresh black asphalt, a yellow center line, white dashed lane markings, light-grey concrete parapets with a terracotta-red trim line and slender white street lamps. Behind and beside the car, the bridge's wide horseshoe-shaped ramp curves gracefully down into vast emerald-green rice paddies, with tree lines, a blue mountain range on the horizon and a bright blue sky full of white cumulus clouds.

Panning motion blur on the road surface, lamp posts and background, while the car stays tack sharp. Golden late-afternoon sunlight sweeping across the glossy pearl-white paint, crisp reflections, realistic shadows. Photorealistic, high detail, 8K.
```

---

## Prompt 3: Flycam đuổi theo đuôi xe ở giờ vàng, khoe dải đèn hậu (tỉ lệ 16:9)

```
Ultra-realistic chase-drone shot, horizontal 16:9, cinematic automotive advertising, golden hour.

The drone follows slightly above and behind a pearl-white Toyota Veloz Cross as it leans into the curve of a horseshoe-shaped bridge ramp. The rear of the car matches the reference exactly: full-width red LED light bar across the tailgate with the Toyota emblem in the center, chrome "VELOZ" lettering below it, a "CROSS" badge on the lower right of the tailgate, roof spoiler, shark-fin antenna, silver rear skid plate, black lower bumper, two-tone 17-inch alloy wheels. Tail lights glowing. Use the car references only for the car's design; no showroom, flags or other cars.

The ramp is part of an anchor-shaped bridge interchange: fresh black asphalt, yellow center line, white dashed lanes, light-grey concrete walls, slender white street lamps. The ramp encloses a bright green rice paddy, and endless rice fields stretch toward a soft blue mountain range under a warm sky with golden, pink-lit cumulus clouds.

Low warm sun backlighting the scene, long shadows across the rice fields, glowing rim light on the car's roofline, gentle motion blur on the road. Photorealistic, rich but natural colors, high detail, 8K.
```

---

## Mẹo dùng trong Flow

- Chọn đúng tỉ lệ khung (9:16 hoặc 16:9) trong phần cài đặt của Flow. Ghi tỉ lệ trong prompt chưa chắc đã đủ.
- Nếu logo, chữ VELOZ, lưới tản nhiệt hay mâm xe ra sai, hãy giữ ảnh đẹp nhất rồi dùng chế độ chỉnh sửa (image-to-image) với câu ngắn như: *"Keep everything the same, fix the front grille to match the reference Toyota Veloz Cross exactly."*
- Nếu cung đường ra sai hình, hãy thêm ảnh flycam thứ hai làm tham chiếu và nhấn mạnh: *"the interchange layout must follow the road reference image exactly."*
- Biển số: thêm *"blank white license plate"* nếu xe sinh ra biển số có chữ lạ.
