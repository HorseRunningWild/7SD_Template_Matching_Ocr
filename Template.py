import cv2
import os
import numpy as np

"""
conda activate TesserOcr
python Template.py
"""
# --- 配置部分 ---
# 指定包含待处理图片的文件夹路径
source_folder = r"D:\JuniorYear\ContempPhyExp\D2_jzx_Vacuum\middle_process"
# 指定输出模板文件夹路径
template_output_folder = "templates"

# 定义要创建的模板文件名映射 (基于字符)
# 移除了小数点 '.'
char_to_filename_map = {
    '0': 'template_0.png',
    '1': 'template_1.png',
    '2': 'template_2.png',
    '3': 'template_3.png',
    '4': 'template_4.png',
    '5': 'template_5.png',
    '6': 'template_6.png',
    '7': 'template_7.png',
    '8': 'template_8.png',
    '9': 'template_9.png',
    'E': 'template_E.png',
    '-': 'template_-.png'
}

# 创建输出文件夹
os.makedirs(template_output_folder, exist_ok=True)

# 获取源文件夹中所有以 .png 结尾的文件
image_files = [f for f in os.listdir(source_folder) if f.endswith('.png')]

print(f"找到 {len(image_files)} 张图片用于创建模板。")

# 处理每一张图片
for image_file in image_files:
    # 构造完整的文件路径
    image_path = os.path.join(source_folder, image_file)
    
    # 读取图像
    image = cv2.imread(image_path)
    if image is None:
        print(f"错误：无法加载图片 {image_path}")
        continue
    
    # 确保图像是彩色图 (BGR)，并获取尺寸
    h, w = image.shape[:2]
    print(f"正在处理: {image_file} (尺寸: {w} x {h})")
    
    # ***************************************************************
    # ********************** 核心修改 ******************************
    # ***************************************************************
    # 计算每个字符的宽度 (总宽度除以5)
    num_chars = 5
    char_width = w // num_chars  # 整数除法
    # ***************************************************************
    # ***************************************************************
    
    # ***************************************************************
    # ********************** 核心修改 ******************************
    # ***************************************************************
    # 分割图片为5个字符区域
    for i in range(num_chars):
        # ***************************************************************
        # ***************************************************************
        
        # 计算起始和结束坐标
        start_x = i * char_width
        # ***************************************************************
        # ********************** 核心修改 ******************************
        # ***************************************************************
        # 最后一个字符到图像末尾
        end_x = (i + 1) * char_width if i < (num_chars - 1) else w
        # ***************************************************************
        # ***************************************************************
        
        # 裁剪单个字符区域
        char_img = image[:, start_x:end_x]
        
        # ***************************************************************
        # ********************** 核心修改 ******************************
        # ***************************************************************
        # 从文件名推断当前字符是什么 (假设文件名是5个字符，如 '35E00')
        filename_without_ext = os.path.splitext(image_file)[0]  # 得到 '35E00'
        filename_chars = list(filename_without_ext)
        
        # 确保文件名有足够的字符
        if i >= len(filename_chars):
             print(f"警告：文件 {image_file} 的名称字符数不足，跳过第 {i+1} 个区域。")
             continue

        # 确定第 i 位的字符
        target_char = filename_chars[i]
        # ***************************************************************
        # ***************************************************************
        
        # 检查这个字符是否在我们的映射表中
        if target_char not in char_to_filename_map:
            print(f"警告：未知字符 '{target_char}' 在文件 {image_file} 的第 {i+1} 位，跳过。")
            continue
            
        # 获取对应的模板文件名
        template_filename = char_to_filename_map[target_char]
        template_path = os.path.join(template_output_folder, template_filename)
        
        # 检查模板文件是否已存在
        if os.path.exists(template_path):
            # 文件已存在，我们选择追加一个序号（例如 _1, _2）来创建新的模板
            base_name, ext = os.path.splitext(template_filename)
            counter = 1
            while os.path.exists(os.path.join(template_output_folder, f"{base_name}_{counter}{ext}")):
                counter += 1
            new_template_filename = f"{base_name}_{counter}{ext}"
            new_template_path = os.path.join(template_output_folder, new_template_filename)
            
            # 保存新模板
            success = cv2.imwrite(new_template_path, char_img)
            if success:
                print(f"  -> 已为字符 '{target_char}' 创建新模板: {new_template_filename}")
            else:
                print(f"  -> 错误：保存模板失败: {new_template_path}")
        else:
            # 文件不存在，直接保存
            success = cv2.imwrite(template_path, char_img)
            if success:
                print(f"  -> 已为字符 '{target_char}' 创建模板: {template_filename}")
            else:
                print(f"  -> 错误：保存模板失败: {template_path}")

print("模板创建完成！请检查 'templates' 文件夹。")
