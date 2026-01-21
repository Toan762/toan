import matplotlib.pyplot as plt 
import numpy as np 
import cv2 as cv 
import datetime
#

#Sử dụng CV vẽ một đường tròn trùng tâm với tâm của ảnh, có bán kính là 100, màu trắng, độ dày 2 pixel.
# plt.imshow(img, cmap='gray')
# plt.show()

# cv.imshow('image', img)
# if cv.waitKey(0) == ord('q'):
#     cv.destroyAllWindows()

# cv.line(img, (0, 0), (N-1, M-1), 255)
#
###img = np.zeros((M, N), dtype=np.uint8)
#cv.line(img, (0, 0), (N-1, M-1), 255)

# sử dụng cv vẽ 1 đường tròn có tâm trùng với tâm của ảnh, có bán kính là 100, màu trắng ,độ dày 2 pixel
#cv.circle(img, (N//2, M//2), 300, 225, 2)


# plt.imshow(img, cmap='gray')
# plt.show()

# cv.imshow('image', img)
# if cv.waitKey(0) == ord('q'):
#     cv.destroyAllWindows()

# cv.line(img, (0, 0), (N-1, M-1), 255)

#m = 50
#n = 50
#c = 3
#cl_img = np.zeros((m, n, 3), dtype=np.uint8)
# cl_img[:,:,1] = 255 # kênh màu xanh lá
#cl_img[:,:,2] = 255 # kênh màu đỏ
# cl_img[:,:,0] = 255 # kênh màu xanh dương

#cv.imshow('color image', cl_img)
#cv.waitKey(0)
#cv.destroyAllWindows()



import cv2
import numpy as np
import math
import datetime
import time

# ======================
# Cấu hình
# ======================
SIZE = 500
CENTER = (SIZE//2, SIZE//2)
RADIUS = 200

roman_nums = ["I","II","III","IV","V",
              ]

roman_colors = [
    (0,255,0),(0,0,255),(255,255,0),
    (255,0,255),(0,255,255)
]

# ======================
# Vòng lặp đồng hồ
# ======================
while True:
    img = np.zeros((SIZE, SIZE, 3), dtype=np.uint8)

    # ======================
    # LEVEL 1: nền tím + mặt tròn
    # ======================
    img[:] = (128, 0, 128)
    cv2.circle(img, CENTER, RADIUS, (255,255,255), 3)

    # ======================
    # LEVEL 5: vạch phút
    # ======================
    for i in range(60):
        angle = math.radians(i * 6 - 90)
        x1 = int(CENTER[0] + (RADIUS - 10) * math.cos(angle))
        y1 = int(CENTER[1] + (RADIUS - 10) * math.sin(angle))

        length = 15 if i % 5 == 0 else 7
        x2 = int(CENTER[0] + (RADIUS - 10 - length) * math.cos(angle))
        y2 = int(CENTER[1] + (RADIUS - 10 - length) * math.sin(angle))

        cv2.line(img, (x1,y1), (x2,y2), (255,255,255), 2)

    # ======================
    # Số La Mã
    # ======================
    for i, num in enumerate(roman_nums):
        angle = math.radians(i * 30 - 90)
        x = int(CENTER[0] + (RADIUS - 35) * math.cos(angle))
        y = int(CENTER[1] + (RADIUS - 35) * math.sin(angle))
        cv2.putText(img, num, (x-15, y+10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8,
                    roman_colors[i], 2, cv2.LINE_AA)

    # ======================
    # Lấy thời gian hiện tại
    # ======================
    now = datetime.datetime.now()
    hour = now.hour % 12
    minute = now.minute
    second = now.second

    # ======================
    # LEVEL 2–4: kim chuyển động logic
    # ======================
    sec_angle = math.radians(second * 6 - 90)
    min_angle = math.radians(minute * 6 + second * 0.1 - 90)
    hour_angle = math.radians(hour * 30 + minute * 0.5 - 90)

    # Kim giờ – xanh dương
    cv2.line(img, CENTER,
             (int(CENTER[0] + 100 * math.cos(hour_angle)),
              int(CENTER[1] + 100 * math.sin(hour_angle))),
             (255,0,0), 6)

    # Kim phút – xanh lá
    cv2.line(img, CENTER,
             (int(CENTER[0] + 150 * math.cos(min_angle)),
              int(CENTER[1] + 150 * math.sin(min_angle))),
             (0,255,0), 4)

    # Kim giây – đỏ
    cv2.line(img, CENTER,
             (int(CENTER[0] + 180 * math.cos(sec_angle)),
              int(CENTER[1] + 180 * math.sin(sec_angle))),
             (0,0,255), 2)

    # Tâm đồng hồ
    cv2.circle(img, CENTER, 6, (0,0,0), -1)

    # ======================
    # Hiển thị
    # ======================
    cv2.imshow("Analog Clock", img)
    if cv2.waitKey(1) & 0xFF == 27:  # ESC để thoát
        break

cv2.destroyAllWindows()

