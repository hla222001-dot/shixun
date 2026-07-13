import cv2
import numpy as np

def main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("摄像头打开失败！")
        return

    while True:
        # 读取摄像头画面
        ret, frame = cap.read()

        if not ret:
            print("读取摄像头画面失败！")
            break

        # 将每一帧转换为灰度图
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Canny边缘检测
        # 适当设置低阈值和高阈值，减少线段断裂
        canny = cv2.Canny(gray, 50, 150)

        # Sobel边缘检测
        # 分别计算x方向和y方向梯度
        sobel_x = cv2.Sobel(gray,cv2.CV_64F,1,0,ksize=3)
        sobel_y = cv2.Sobel(gray,cv2.CV_64F,0,1,ksize=3)

        # 将梯度转换为绝对值并转成uint8类型
        sobel_x = cv2.convertScaleAbs(sobel_x)
        sobel_y = cv2.convertScaleAbs(sobel_y)

        # 融合x方向和y方向Sobel结果
        sobel = cv2.addWeighted(sobel_x, 0.5,sobel_y, 0.5,0)

        # 对Sobel图像进行反向二值化
        # 像素值低于40变成255
        # 像素值大于等于40变成0
        _, sobel_binary_inv = cv2.threshold(sobel,40,255,cv2.THRESH_BINARY_INV)

        # 同时显示三个窗口
        cv2.imshow("Canny", canny)
        cv2.imshow("Sobel", sobel)
        cv2.imshow("Sobel Binary INV", sobel_binary_inv)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()