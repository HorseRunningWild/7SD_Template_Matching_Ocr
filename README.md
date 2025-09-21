## $\textcolor{blue}{项目作用}$

一套流程可以简单地将你在~~SYSU近代物理真空材料实验~~中拍摄的视频中的数字（七段数码管"7-Segment Display"字体）进行OCR。（虽然可能需要小幅度的人工校对和调参）。

![原始视频截图](image.png)

![最终结果可视化](image-1.png)
## $\textcolor{blue}{文件概览}$

- `Template.py`:用于将切割出的数字区域等距分隔为5个模板字符。同一个字符可以存在多个模板。

- `Video_Ocr_pair.ipynb`:

## $\textcolor{blue}{运行顺序}$

- 首先试运行`Video_Ocr_pair.ipynb`，观察`middle_process`文件夹中切割出来的图片位置，并自行调整下面的参数，以获得最佳的图片区域：
    ```python
    # --- 数字区域裁剪参数 (请根据实际情况调整) ---
    CROP_ROI_X = 506  # 裁剪区域左上角 x 坐标
    CROP_ROI_Y = 80   # 裁剪区域左上角 y 坐标
    CROP_ROI_W = 140  # 裁剪区域宽度
    CROP_ROI_H = 70   # 裁剪区域高度
    ```
- 得到最佳图片区域后，为``middle_process`中的图片打上标签：
    ![alt text](53E-4.png)
    譬如上图的标签为: 53E-4  。并且请注意，删除未打上标签的图片。然后调用`Template.py`。

- 获取模板后，即可开始正常运行`Video_Ocr_pair.ipynb`。大量可调参数等你体验。

    ```python
    # --- 新增：分段处理开关 ---
    ENABLE_PART = False  # 设置为 True 启用分段处理，False 则使用统一的时间间隔

    # --- 分段处理参数 (仅在 ENABLE_PART = True 时有效) ---
    First_interval = 1    # 第一部分的时间间隔（秒）
    Second_interval = 3   # 第二部分的时间间隔（秒）
    Part1_end_time = 120  # 第一部分的结束时间（秒）

    # --- 统一处理参数 (仅在 ENABLE_PART = False 时有效) ---
    UNIFORM_INTERVAL = 1  # 统一处理时的时间间隔（秒）

    # --- 新增：Filter 参数 ---
    # 设置为 True 以启用时间滤波器
    ENABLE_FILTER = True  # 将此值设为 True 或 False 来开启或关闭滤波器
    F1_time = 0  # 滤波器参数 F1_time (开始强制修改的时间点)
    F2_time = 100  # 滤波器参数 F2_time (中间强制修改的时间点)
    F3_time = 345 # 新增：滤波器参数 F3_time (停止强制修改的时间点，之后恢复正常处理)
    F1_num = 4    # F1_time 到 F2_time 之间强制的第五位数字
    F2_num = 4    # F2_time 到 F3_time 之间强制的第五位数字
    # 注意：t <= F1_time 或 t >= F3_time 时，不进行强制修改，使用OCR原始结果

    # --- 新增：ABOVE_ZERO 参数 ---
    ABOVE_ZERO = False # 设置为 True 强制第四位为 '0'，False 则根据第五位动态调整
    ```
- *注：*`Video_Ocr_pair.ipynb`的最后一个Cell还有**后处理与识别矫正**的Code。