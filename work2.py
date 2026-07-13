import cv2
hua = cv2.imread('hua.png')#读取原图
hua_gray = cv2.cvtColor(hua,cv2.COLOR_BGR2GRAY)#灰度图的处理
cv2.imshow('hua_b',hua_gray)
cv2.waitKey(0)
ret, hua_binary = cv2.threshold(hua_gray, 245, 255, cv2.THRESH_BINARY)#阈值处理为二值
cv2.imshow( 'hua_binary',hua_binary)
cv2.waitKey(0)
contours,hierarchy = cv2.findContours(hua_binary, cv2.RETR_TREE, cv2.CHAIN_APPROX_NONE)
image_1 = hua.copy()
cv2.drawContours(image=image_1, contours=contours[1], contourIdx=-1,color=(0,0,255),thickness=2)
cv2.imshow('image_1', image_1)
cv2.waitKey(0)

# 设置近似精度：0.005倍轮廓周长
epsilon = 0.005 * cv2.arcLength(contours[1],True)
# 轮廓多边形近似
approx = cv2.approxPolyDP(contours[1], epsilon,True)

# 打印原始轮廓、近似轮廓点数量
print(contours[1].shape)
print(approx.shape)

image_2 = image_1.copy()
# 绘制近似后的轮廓
cv2.drawContours(image_2, [approx], contourIdx=-1, color=(0, 255, 0), thickness=3)
cv2.imshow('image_2', image_2)
cv2.waitKey(0)