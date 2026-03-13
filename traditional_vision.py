import sys
import cv2
import numpy as np
import os

def process_image(cropped_img):
    # BGR颜色空间分解
    B, G, R = cv2.split(cropped_img)

    # 对每个颜色通道设置阈值并获取二值掩码
    _, R = cv2.threshold(R, 160, 220, cv2.THRESH_BINARY)
    _, G = cv2.threshold(G, 200, 235, cv2.THRESH_BINARY)
    _, B = cv2.threshold(B, 240, 255, cv2.THRESH_BINARY)

    # 使用位运算符结合R, G, B通道的二值掩码
    whiteMask = cv2.bitwise_and(R, G)
    whiteMask = cv2.bitwise_and(whiteMask, B)

    # 开闭操作去除细微区域
    kernel = np.ones((5, 5), np.uint8)
    whiteMask = cv2.morphologyEx(whiteMask, cv2.MORPH_OPEN, kernel)

    # 二值化
    _, whiteMask = cv2.threshold(whiteMask, 127, 255, cv2.THRESH_BINARY)

    # 寻找轮廓
    contours, _ = cv2.findContours(whiteMask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    # 计算整张图片的总面积的0.01%
    img_height, img_width = whiteMask.shape[:2]
    total_area_threshold = (img_height * img_width) * 0.0001

    # 初始化计数器
    num_large_shapes = 0

    # 遍历所有轮廓
    for contour in contours:
        # 计算当前轮廓的面积
        shape_area = cv2.contourArea(contour)

        # 检查面积是否大于图片总面积的0.01%
        if shape_area > total_area_threshold:
            num_large_shapes += 1

    # 返回结果：True 表示有喷嘴，False 表示无喷嘴
    return num_large_shapes > 0

def annotate_image(img, num_objects, grid_size, scale_percent=20):
    # 假设物体均匀排列，计算每个物体的边界框坐标
    step_x = img.shape[1] // grid_size
    step_y = img.shape[0] // grid_size

    for i in range(num_objects):
        # 计算边界框坐标
        x_start = (i % grid_size) * step_x
        y_start = (i // grid_size) * step_y
        x_end = x_start + step_x
        y_end = y_start + step_y

        # 裁剪图像
        cropped_img = img[y_start:y_end, x_start:x_end]

        # 检测是否有喷嘴
        has_nozzle = process_image(cropped_img)

        # 如果无喷嘴，用绿色标注no
        if not has_nozzle:
            label = "no"
            cv2.putText(img, label, (x_start, y_start + 200), cv2.FONT_HERSHEY_SIMPLEX, 10, (0, 255, 0), 10)

    # 绘制分割线
    for i in range(grid_size):
        # 水平分割线
        cv2.line(img, (0, i * step_y), (img.shape[1], i * step_y), (255, 255, 255), 3)
        # 垂直分割线
        cv2.line(img, (i * step_x, 0), (i * step_x, img.shape[0]), (255, 255, 255), 3)

    # 等比例缩放图像
    width = int(img.shape[1] * scale_percent / 100)
    height = int(img.shape[0] * scale_percent / 100)
    dim = (width, height)
    resized_img = cv2.resize(img, dim, interpolation=cv2.INTER_AREA)

    # # 显示图像
    # cv2.imshow('Annotated Image', resized_img)
    # cv2.waitKey(0)
    # cv2.destroyAllWindows()

    # 指定输出文件夹和文件名
    output_folder = r'D:\yolov5-master\yolov5-master\runs\detect'
    output_path = os.path.join(output_folder, 'annotated_image.png')
    # 保存图像到文件
    cv2.imwrite(output_path, resized_img)

def main():
    # 检查命令行参数数量
    if len(sys.argv) < 2:
        print("Usage: python annotate.py <image_path>")
        sys.exit(1)

    # 获取命令行参数传递的图像路径
    image_path = sys.argv[1]

    # 确保图片路径有效
    if not os.path.isfile(image_path):
        print(f"Error: File not found - {image_path}")
        sys.exit(1)

    # 读取原始图像
    img = cv2.imread(image_path)
    if img is None:
        print(f"Error: Unable to load image at {image_path}")
        sys.exit(1)

    # 调用函数，假设物体总数为4，排列为2x2网格
    annotate_image(img, num_objects=4, grid_size=2)

if __name__ == "__main__":
    main()