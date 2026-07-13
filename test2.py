# # --------轮廓检测--------
# # 查找轮廓的API: image, contours, hierarchy = cv2.findContours(img, mode, method)#
# # 参数: img: 需要实现轮廓检测的原图
# # mode: 轮廓的检索模式,主要有四种方式:
# # cv2.RETR_EXTERNAL: 只检测外轮廓,所有子轮廓被忽略
# # cv2.RETR_LIST: 检测的轮廓不建立等级关系,所有轮廓属于同一等级
# # cv2.RETR_CCOMP: 返回所有的轮廓,只建立两个等级的轮廓。一个对象的外轮廓为第1级组织结构。
# #     而对象内部中空的轮廓为第2级组织结构,空洞中的任何对象的轮廓又是第 1 级组织结构。
# # --> cv2.RETR_TREE: 返回所有的轮廓,建立一个完整的组织结构的轮廓。
# # method: 轮廓的近似方法,主要有以下两种:
# # --> cv2.CHAIN_APPROX_NONE: 存储所有的轮廓点。
# # cv2.CHAIN_APPROX_SIMPLE: 压缩模式,只保留该方向的终点坐标,例如一个矩形轮廓只需4个点来保存轮廓信息。
# # 返回: image: 返回处理的原图
# # contours: 包含图像中所有轮廓的list对象。其中每一个独立的轮廓信息以边界点坐标(x,y)的形式储存在numpy数组中。

# import cv2
# phone = cv2.imread('phone.png')#读取原图
# phone_gray = cv2.cvtColor(phone,cv2.COLOR_BGR2GRAY)#灰度图的处理
# cv2.imshow('phone_b',phone_gray)
# cv2.waitKey(0)
# # phone_gray = cv2.imread('phone.png',0) #读取灰度图
# ret, phone_binary = cv2.threshold(phone_gray, 120, 255, cv2.THRESH_BINARY)#阈值处理为二值
# cv2.imshow( 'phone_binary',phone_binary)
# cv2.waitKey(0)
# hierarchy = cv2.findContours(phone_binary, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)[-1]
# contours = cv2.findContours(phone_binary, cv2.RETR_TREE, cv2.CHAIN_APPROX_NONE)[-2]  # 通用
# print(hierarchy)
# print(len(contours))
# # 轮廓的绘制
# # cv2.drawContours(image, contours, contourIdx, color, thickness=None,
# #                 lineType=None, hierarchy=None, maxLevel=None, offset=None)
# # 参数含义如下:
# # image:要在其上绘制轮廓的输入图像。
# # contours:轮廓列表,通常由cv2.findContours()函数返回。
# # contourIdx:要绘制的轮廓的索引,如果为负数,则绘制所有轮廓。 -1
# # color:轮廓的颜色,以BGR格式表示,例如,(0, 255, 0)表示绿色。
# # thickness:轮廓线的粗细。默认值为1。
# # lineType:轮廓线的类型,默认值为cv2.LINE_8.
# # hierarchy:轮廓层次结构,通常由cv2.findContours()函数返回。
# # maxLevel:绘制的最大轮廓层级,默认值为None,表示绘制所有层级。
# # offset:轮廓点的偏移量,默认值为None.

# image_copy = phone.copy()
# cv2.drawContours(image=image_copy, contours=contours, contourIdx=-1,color=(0,255,0),thickness=2)
# cv2.imshow('Contours_show', image_copy)
# cv2.waitKey(0)
# # for i in range(len(contours)):
# #     image_copy = cv2.drawContours(image=image_copy, contours=contours, contourIdx=i,color=(0,255,0),thickness=3)
# #     cv2.imshow('Contours_show', image_copy)
# #     cv2.waitKey(0)


# '''轮廓特征'''
# # cv2.contourArea(contour[, oriented]) → retval        轮廓面积
# # contour: 顶点构成的二维向量组（如轮廓列表contours中的一个轮廓）
# # oriented: 定向区域标志，默认值为False，返回面积的绝对值，Ture 时则根据轮廓方向返回带符号的数值

# import cv2
# phone = cv2.imread('phone.png')#读取原图
# phone_gray = cv2.cvtColor(phone,cv2.COLOR_BGR2GRAY)#灰度图的处理
# ret, phone_binary = cv2.threshold(phone_gray, 120, 255, cv2.THRESH_BINARY)#阈值处理为二值
# contours = cv2.findContours(phone_binary, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)[-2]
# area_0 = cv2.contourArea(contours[0])      #轮廓面积
# print(area_0)
# area_1 = cv2.contourArea(contours[1])
# print(area_1)

# # arcLength(InputArray curve, bool closed)            轮廓周长
# # curve, 输入的二维点集（轮廓顶点），可以是 vector 或 Mat 类型。
# # closed, 用于指示曲线是否封闭。

# length = cv2.arcLength(contours[0],closed=True)
# print(length)
# # for i in contours:
# #     print(cv2.contourArea(i))
# # 根据面积显示特定轮廓
# a_list=[]
# for i in contours:
#     if cv2.contourArea(i)>10000:
#         a_list.append(i)
# image_copy = phone.copy()
# image_copy = cv2.drawContours(image=image_copy, contours=a_list, contourIdx=-1,color=(0,255,0),thickness=3)
# cv2.imshow( 'Contours_show_10000', image_copy)
# cv2.waitKey(0)

# # '''轮廓定位好方法  根据轮廓面积进行排序'''
# sortcnt = sorted(contours, key=cv2.contourArea, reverse=True)[0]  # 选取最大面积的轮廓
# image_contours = cv2.drawContours(image_copy, contours= [sortcnt],contourIdx=-1,color=(0,0,255),thickness=3)#绘制轮廓
# cv2.imshow('image_contours',image_contours)
# cv2.waitKey(0)



# import cv2
# # ===================== 1. 轮廓外接圆绘制 =====================
# # 读取原图
# phone = cv2.imread('phone.png')
# # 转为灰度图
# phone_gray = cv2.cvtColor(phone, cv2.COLOR_BGR2GRAY)
# # 二值化处理
# ret, phone_binary = cv2.threshold(phone_gray, 120, 255, cv2.THRESH_BINARY)
# # 查找轮廓
# contours = cv2.findContours(phone_binary, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)[-2]
# # 选取第6个轮廓
# cnt = contours[6]
# # 计算最小外接圆
# (x, y), r = cv2.minEnclosingCircle(cnt)
# center = (int(x), int(y))
# # 在原图绘制外接圆
# phone_circle = cv2.circle(phone, center, int(r), color=(0, 255, 0), thickness=2)
# cv2.imshow('phone_circle', phone_circle)
# cv2.waitKey(0)

# # ===================== 2. 最小外接矩形绘制 =====================
# # 重新读取图像（复用流程）
# phone = cv2.imread('phone.png')
# phone_gray = cv2.cvtColor(phone, cv2.COLOR_BGR2GRAY)
# ret, phone_thresh = cv2.threshold(phone_gray, 120, 255, cv2.THRESH_BINARY)
# contours = cv2.findContours(phone_thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)[-2]
# cnt = contours[6]
# # 获取最小外接矩形坐标、宽高
# x, y, w, h = cv2.boundingRect(cnt)
# # 绘制矩形
# phone_rectangle = cv2.rectangle(phone_circle, pt1=(x, y), pt2=(x+w, y+h), color=(0, 255, 0), thickness=2)
# cv2.imshow('phone_rectangle', phone_rectangle)
# cv2.waitKey(0)

# # ===================== 3. 轮廓近似（多边形拟合 approxPolyDP） =====================
# phone = cv2.imread('phone.png')
# phone_gray = cv2.cvtColor(phone, cv2.COLOR_BGR2GRAY)
# ret, phone_thresh = cv2.threshold(phone_gray, 120, 255, cv2.THRESH_BINARY)
# # 查找轮廓，存储完整轮廓点
# # image, contours, hierarchy = cv2.findContours(phone_thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_NONE)
# contours = cv2.findContours(phone_thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_NONE)[-2]
# # 设置近似精度：0.01倍轮廓周长
# epsilon = 0.01 * cv2.arcLength(contours[0],True)
# # 轮廓多边形近似
# approx = cv2.approxPolyDP(contours[0], epsilon,True)

# # 打印原始轮廓、近似轮廓点数量
# print(contours[0].shape)
# print(approx.shape)

# # 复制原图用于绘制
# phone_new = phone.copy()
# # 绘制近似后的轮廓
# image_contours = cv2.drawContours(phone_new, [approx], contourIdx=-1, color=(0, 255, 0), thickness=3)
# cv2.imshow('phone', phone)
# cv2.imshow('image_contours', image_contours)
# cv2.waitKey(0)







# # ----------------模板匹配----------------
# # cv2.matchTemplate(image, templ, method, result=None, mask=None)
# # image: 待搜索图像
# # templ: 模板图像
# # method: 计算匹配程度的方法,可以有：
# # TM_SQDIFF 平方差匹配法；该方法采用平方差来进行匹配；匹配越好，值越小；匹配越差，值越大。
# # TM_CCORR 相关匹配法；该方法采用乘法操作；数值越大表明匹配程度越好。
# # TM_CCOEFF 相关系数匹配法；数值越大表明匹配程度越好。
# # TM_SQDIFF_NORMED 归一化平方差匹配法，匹配越好，值越小；匹配越差，值越大。
# # TM_CCORR_NORMED 归一化相关匹配法，数值越大表明匹配程度越好。
# #-> TM_CCOEFF_NORMED 归一化相关系数匹配法，数值越大表明匹配程度越好。

# import cv2
# kele = cv2.imread('apple.jpg')
# template = cv2.imread('apple2.jpg')
# cv2.imshow('apple', kele)
# cv2.imshow('template', template)
# cv2.waitKey(0)

# h, w = template.shape[:2]
# res = cv2.matchTemplate(kele, template, cv2.TM_CCOEFF_NORMED)  # 返回匹配结果的矩阵,其中每个元素表示该位置与模板的匹配程度
# # cv2.minMaxLoc可以获取矩阵中的最小值和最大值，以及最小值的索引号和最大值的索引号
# min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(res)  # 最小值、最大值、最小值位置、最大值位置
# top_left = max_loc
# bottom_right = (top_left[0] + w, top_left[1] + h)
# kele_template = cv2.rectangle(kele, top_left, bottom_right, color=(0, 255, 0), thickness=2)  # 绘制矩形

# cv2.imshow('apple_template', kele_template)
# cv2.waitKey(0)




# 导入 argparse 模块，它提供了一种方式来处理命令行参数
import argparse

# 创建 ArgumentParser 对象，这个对象将用于定义和解析命令行参数
parser = argparse.ArgumentParser()

# 添加一个字符串类型的参数 SERIAL_PORT1，用于指定第一个报警器的串口号
# 如果没有在命令行中指定，则使用默认值 'COM5'
# 当用户使用 -h 或 --help 选项时，将显示此参数的帮助信息
parser.add_argument("--SERIAL_PORT1", type=str, default='COM5', help='第一个报警器的串口号')

# 添加一个整数类型的参数 area_thred，用于设定物体面积的阈值
# 默认值为 1600，如果没有在命令行中指定，则使用这个默认值
parser.add_argument("--area_thred", type=int, default=1600, help='物体面积的阈值')

# 添加一个浮点类型的参数 confid_level，用于设定识别的置信度
# 默认值为 0.8，如果没有在命令行中指定，则使用这个默认值
parser.add_argument("--confid_level", type=float, default=0.8, help='识别的置信度')

# 添加一个整数类型的参数 aaa，默认值为 100
parser.add_argument("--aaa", type=int, default=100)

# 添加一个整数类型的参数 bbb，默认值为 10
# 支持短参数 -b 与长参数 --bbb 两种写法
parser.add_argument("-b", "--bbb", type=int, default=10)

# 使用 parse_args() 方法解析命令行参数，返回 Namespace 对象存放所有参数
# 如果参数在命令行中被指定，则使用传入值；否则使用默认值
opt = parser.parse_args()

# 从 opt 对象中获取参数 aaa、bbb 的值
a = opt.aaa
b = opt.bbb

# 打印参数 aaa 和 bbb 的和
print(a + b)