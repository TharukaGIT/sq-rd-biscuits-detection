import cv2
import numpy as np
import os

base_path = os.path.dirname(os.path.abspath(__file__))

input_folder = r"F:\image biscuit\Input_pic"

output_folder = os.path.join(base_path, "output_images")

if not os.path.exists(output_folder):
    os.makedirs(output_folder)

image_files = [f for f in os.listdir(input_folder)
               if f.lower().endswith(('.png', '.jpg', '.jpeg'))]

if not image_files:
    print(f"No images found in {input_folder}")
    exit()

for file_name in image_files:

    img_path = os.path.join(input_folder, file_name)
    image = cv2.imread(img_path)

    if image is None:
        continue

    output = image.copy()

    blur = cv2.GaussianBlur(image, (7, 7), 0)
    hsv = cv2.cvtColor(blur, cv2.COLOR_BGR2HSV)

    lower = np.array([10, 80, 80])
    upper = np.array([35, 255, 255])

    mask = cv2.inRange(hsv, lower, upper)

    kernel = np.ones((7, 7), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel, iterations=2)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel, iterations=1)

    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    areas = [cv2.contourArea(c) for c in contours if cv2.contourArea(c) > 3000]
    max_area = max(areas) if areas else 0

    intact_count = 0
    broken_count = 0

    for cnt in contours:

        area = cv2.contourArea(cnt)
        if area < 3000:
            continue

        (xc, yc), radius = cv2.minEnclosingCircle(cnt)
        circle_area = np.pi * radius * radius
        circle_score = area / circle_area if circle_area > 0 else 0

        rect = cv2.minAreaRect(cnt)
        rw, rh = rect[1]
        rect_area = rw * rh if (rw > 0 and rh > 0) else 0
        rect_score = area / rect_area if rect_area > 0 else 0

        hull = cv2.convexHull(cnt)
        hull_area = cv2.contourArea(hull)
        solidity = area / hull_area if hull_area > 0 else 0

        best_shape = max(circle_score, rect_score)

        is_shape = best_shape > 0.85
        is_solid = solidity > 0.96
        is_big = area > (max_area * 0.75)

        x, y, w, h = cv2.boundingRect(cnt)

        if is_shape and is_solid and is_big:
            label = "Intact Biscuit"
            color = (0, 255, 0)
            intact_count += 1
        else:
            label = "Broken Biscuit"
            color = (0, 0, 255)
            broken_count += 1

        cv2.drawContours(output, [cnt], -1, color, 3)
        cv2.rectangle(output, (x, y), (x + w, y + h), color, 2)

        cv2.putText(output, label, (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)

    save_name = f"result_{file_name}"
    cv2.imwrite(os.path.join(output_folder, save_name), output)

    print(f"{file_name} → Intact: {intact_count}, Broken: {broken_count}")

print("\n✅ All images processed. Check 'output_images' folder.")