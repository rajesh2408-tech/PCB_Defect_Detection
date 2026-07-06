import cv2
from Inspection_ReNet import run_inspection

# --------------------------------------------------
# IMAGE PATHS
# --------------------------------------------------

template_path = "/Users/cherukurajesh/Desktop/pcb_defect_system/PCB_DATASET/PCB_USED/01.JPG"
test_path = "/Users/cherukurajesh/Desktop/pcb_defect_system/PCB_DATASET/images/Missing_hole/01_missing_hole_09.jpg"

# --------------------------------------------------
# RUN INSPECTION
# --------------------------------------------------

detections, aligned_image = run_inspection(template_path, test_path)

if aligned_image is None:
    print("Error loading images")
    exit()

output = aligned_image.copy()

# --------------------------------------------------
# DRAW RESULTS
# --------------------------------------------------

for det in detections:
    x, y, w, h = det["box"]
    label = det["label"]
    confidence = det["confidence"]

    # Red bounding box
    cv2.rectangle(output, (x, y), (x+w, y+h), (0, 0, 255), 3)

    # Large label text
    cv2.putText(
        output,
        f"{label.upper()} ({confidence:.2f})",
        (x, y - 10 if y - 10 > 25 else y + 35),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.0,
        (0, 0, 255),
        3
    )

# --------------------------------------------------
# SHOW TOTAL DEFECT COUNT
# --------------------------------------------------

cv2.putText(
    output,
    f"TOTAL DEFECTS: {len(detections)}",
    (20, 45),
    cv2.FONT_HERSHEY_SIMPLEX,
    1.2,
    (0, 0, 255),
    3
)

# --------------------------------------------------
# DISPLAY OUTPUT
# --------------------------------------------------

cv2.imshow("PCB Inspection Result", output)
cv2.waitKey(3000)
cv2.destroyAllWindows()

# --------------------------------------------------
# OPTIONAL: SAVE RESULT IMAGE
# --------------------------------------------------

cv2.imwrite("inspection_result.jpg", output)
print("Result saved as inspection_result.jpg")