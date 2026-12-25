# Ngân sách hình ảnh · Tập 20 · V0.8

Trần 100 giây, tính riêng cho thời lượng lên hình và cho giây bị tính phí. Kế hoạch dùng **80 giây** với 17 clip, giữ **20 giây** cho lượt lỗi hoặc làm tròn. Chưa sinh clip nào, đã tính phí 0 giây.

Nếu công cụ chỉ cho chọn 5 giây một lượt, năm clip 4 giây sẽ tính phí 5 giây. Khi đó tổng dự kiến là 85 giây, còn dư 15 giây. Nếu công cụ tính tối thiểu 8 hoặc 10 giây một lượt thì kế hoạch này vượt trần, phải bỏ clip từ cuối bảng trước khi tạo.

| Ưu tiên | Clip | Cue | Giây | Hành động | Vì sao cần chuyển động | Nếu bỏ |
|---:|---|---|---:|---|---|---|
| 1 | V01 | C01 | 5 | A lone sailor in a coat of white and grey albatross feathers stands on black lava rock, back three-quarters to camera, as a dismasted Edo coastal vessel drifts toward the shore in front of him. Sailor and vessel share one frame from the first second | Khung mở, người và tàu trong một hình | Ảnh tĩnh cùng khung hình, đẩy máy chậm, giữ nhãn |
| 2 | V16 | C52 | 5 | A man in a feather coat watches from black rock as a wooden vessel comes apart in the surf in front of him | Quay lại khung mở với nghĩa mới | Ảnh tĩnh cùng khung hình, đẩy máy chậm, giữ nhãn |
| 3 | V02 | C01 | 5 | The dismasted vessel rolls broadside to the surf and shudders as a swell lifts it onto the outer rocks. The hull stays whole | Con tàu tới không phải để cứu | Ảnh tĩnh cùng khung hình, đẩy máy chậm, giữ nhãn |
| 4 | V17 | C52 | 5 | Planks and iron nails roll up the black sand in clean foam and come to rest near the camera | Gỗ và đinh lộ ra, trả lời hook | Ảnh tĩnh cùng khung hình, đẩy máy chậm, giữ nhãn |
| 5 | V12 | C39 | 5 | The patched wooden boat slides down the rock cut on rollers and meets the first wave as men haul and jump aboard | Mười hai năm dồn vào một lần hạ thuyền | Ảnh tĩnh cùng khung hình, đẩy máy chậm, giữ nhãn |
| 6 | V13 | C39 | 5 | A sail stitched from many worn garments snaps open and fills, and the boat leans and begins to move | Buồm bằng quần áo có gió thật hay không | Ảnh tĩnh cùng khung hình, đẩy máy chậm, giữ nhãn |
| 7 | V08 | C20 | 5 | A group of shipwrecked sailors stop, recoil and scramble back down the rocks as three long-haired men in bird skins step out of a cave | Người mới bỏ chạy, ảnh tĩnh khó tả được cú giật mình | Ảnh tĩnh cùng khung hình, đẩy máy chậm, giữ nhãn |
| 8 | V14 | C43 | 4 | A mourner in plain dark clothes turns around, sees someone at the gate and slowly lowers his hands | Người trong lễ quay lại nhìn | Ảnh tĩnh cùng khung hình, đẩy máy chậm, giữ nhãn |
| 9 | V03 | C07 | 5 | The mast of the wooden cargo boat cracks and falls over the side in a gale while men drop flat on the deck | Mất cột buồm, từ đây chỉ còn trôi | Ảnh tĩnh cùng khung hình, đẩy máy chậm, giữ nhãn |
| 10 | V09 | C23 | 5 | A man in a feather coat raises one open hand and speaks, and the climbing sailors freeze, then lean toward him | Hai nhóm gặp nhau | Ảnh tĩnh cùng khung hình, đẩy máy chậm, giữ nhãn |
| 11 | V06 | C15 | 4 | A great flock of white albatrosses runs downslope into the wind and lifts off over the sea | Cả đàn chim bỏ đi cùng lúc | Ảnh tĩnh cùng khung hình, đẩy máy chậm, giữ nhãn |
| 12 | V05 | C14 | 5 | Rain falls into a long row of upright white eggshells and the water inside them trembles and rises | Vỏ trứng đầy dần, hình sẽ gặp lại năm 1868 | Ảnh tĩnh cùng khung hình, đẩy máy chậm, giữ nhãn |
| 13 | V11 | C34 | 5 | Men swing mallets onto chisels and split black rock, chips jumping, the sea visible below them | Đục đá | Ảnh tĩnh cùng khung hình, đẩy máy chậm, giữ nhãn |
| 14 | V04 | C11 | 4 | The white covering on the slope stirs. Hundreds of large white seabirds with pale yellow heads lift their heads and shuffle on their nests | Lớp tuyết hóa ra là chim | Ảnh tĩnh cùng khung hình, đẩy máy chậm, giữ nhãn |
| 15 | V10 | C29 | 4 | Wet hands grip a weathered plank and pull it out of the foam onto black sand | Kéo tấm ván khỏi sóng | Ảnh tĩnh cùng khung hình, đẩy máy chậm, giữ nhãn |
| 16 | V15 | C49 | 5 | Field workers carry ventilated crates across short grass, a chick visible through one opening, a helicopter with slowing rotor beyond | Chim được con người đưa đi | Ảnh tĩnh cùng khung hình, đẩy máy chậm, giữ nhãn |
| 17 | V07 | C15 | 4 | Loose feathers settle on an empty black slope while the last birds shrink into the distance | Sườn đảo trống | Ảnh tĩnh cùng khung hình, đẩy máy chậm, giữ nhãn |

Trước mỗi lượt tạo: cộng số giây đã tính phí trong `Render-Log.csv` với phần còn lại. Nếu quá 100 thì bỏ clip ở cuối bảng. Không tự tạo lại.
