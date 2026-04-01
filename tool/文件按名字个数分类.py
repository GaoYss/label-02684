#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""文件按名字个数分类工具 - 根据文件名中分隔符分割后的名字个数进行分类"""

import sys
import os
import shutil
import tempfile
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QComboBox, QFileDialog,
    QRadioButton, QButtonGroup, QGroupBox, QScrollArea,
    QSpinBox, QMessageBox, QFrame, QSizePolicy, QCheckBox
)
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QFont, QIcon, QColor, QPalette, QPixmap, QPainter, QPen, QPolygon
from PyQt5.QtCore import QPoint

# 生成下拉箭头图标
_arrow_dir = tempfile.mkdtemp()
_arrow_path = os.path.join(_arrow_dir, "combo_arrow.png")

def _create_arrow_icon():
    pixmap = QPixmap(12, 12)
    pixmap.fill(QColor(0, 0, 0, 0))
    painter = QPainter(pixmap)
    painter.setRenderHint(QPainter.Antialiasing)
    painter.setPen(Qt.NoPen)
    painter.setBrush(QColor("#cccccc"))
    triangle = QPolygon([QPoint(1, 3), QPoint(11, 3), QPoint(6, 10)])
    painter.drawPolygon(triangle)
    painter.end()
    pixmap.save(_arrow_path)
    return _arrow_path.replace("\\", "/")

# ==================== 常量定义 ====================

FILE_TYPE_MAP = {
    "全部文件": ["*"],
    "视频文件": [".mp4", ".avi", ".mkv", ".mov", ".wmv", ".flv", ".webm", ".m4v", ".rmvb", ".rm", ".3gp", ".ts"],
    "图片文件": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".svg", ".tiff", ".tif", ".ico", ".raw", ".psd"],
    "音频文件": [".mp3", ".wav", ".flac", ".aac", ".ogg", ".wma", ".m4a", ".ape", ".alac"],
    "文档文件": [".doc", ".docx", ".pdf", ".txt", ".rtf", ".odt", ".xls", ".xlsx", ".ppt", ".pptx", ".csv"],
    "压缩文件": [".zip", ".rar", ".7z", ".tar", ".gz", ".bz2", ".xz", ".tar.gz", ".tar.bz2"],
    "代码文件": [".py", ".js", ".ts", ".java", ".c", ".cpp", ".h", ".cs", ".go", ".rs", ".html", ".css", ".json", ".xml"],
    "自定义类型": [],
}

COMPARE_CONDITIONS = ["等于", "大于", "小于", "范围内"]

FOLDER_NAME_FORMATS = [
    "{count}个名字",
    "名字数量_{count}",
    "{condition}_{count}个",
    "分类_{count}",
    "{count}_names",
]

STYLE_SHEET = """
/* ===== VSCode Dark Theme ===== */
QMainWindow {
    background-color: #1e1e1e;
}
QWidget {
    background-color: #1e1e1e;
    color: #cccccc;
    font-family: "Segoe UI", "SF Pro Text", "Helvetica Neue", sans-serif;
    font-size: 13px;
}
QGroupBox {
    font-weight: bold;
    border: 1px solid #3c3c3c;
    border-radius: 6px;
    margin-top: 28px;
    padding: 12px 12px 10px 12px;
    background-color: #252526;
    color: #cccccc;
}
QGroupBox::title {
    subcontrol-origin: margin;
    subcontrol-position: top left;
    left: 0px;
    top: 8px;
    padding: 0 4px;
    color: #e0e0e0;
    background-color: transparent;
}
QLabel {
    color: #cccccc;
    background-color: transparent;
}
QPushButton {
    padding: 4px 14px;
    border: 1px solid #4d4d4d;
    border-radius: 4px;
    background-color: #3c3c3c;
    color: #cccccc;
    min-height: 28px;
    max-height: 28px;
}
QPushButton:hover {
    background-color: #505050;
    border-color: #6a6a6a;
}
QPushButton:pressed {
    background-color: #2a2a2a;
}
QPushButton#primaryBtn {
    background-color: #0e639c;
    color: #ffffff;
    border: 1px solid #1177bb;
    font-weight: bold;
}
QPushButton#primaryBtn:hover {
    background-color: #1177bb;
}
QPushButton#primaryBtn:pressed {
    background-color: #0d5689;
}
QPushButton#dangerBtn {
    background-color: #c72e2e;
    color: #ffffff;
    border: 1px solid #a82020;
}
QPushButton#dangerBtn:hover {
    background-color: #e04040;
}
QPushButton#successBtn {
    background-color: #2ea043;
    color: #ffffff;
    border: 1px solid #238636;
}
QPushButton#successBtn:hover {
    background-color: #3fb950;
}
QComboBox {
    padding: 4px 8px;
    border: 1px solid #4d4d4d;
    border-radius: 4px;
    background-color: #3c3c3c;
    color: #cccccc;
    min-height: 28px;
    max-height: 28px;
    selection-background-color: #094771;
}
QComboBox:hover {
    border-color: #6a6a6a;
}
QComboBox::drop-down {
    border: none;
    width: 24px;
    subcontrol-position: center right;
}
QComboBox::down-arrow {
    image: url(ARROW_PATH_PLACEHOLDER);
    width: 12px;
    height: 12px;
}
QComboBox QAbstractItemView {
    background-color: #2d2d2d;
    color: #cccccc;
    border: 1px solid #4d4d4d;
    selection-background-color: #094771;
    selection-color: #ffffff;
}
QSpinBox {
    padding: 4px 8px;
    border: 1px solid #4d4d4d;
    border-radius: 4px;
    background-color: #3c3c3c;
    color: #cccccc;
    min-height: 28px;
    max-height: 28px;
    selection-background-color: #094771;
}
QSpinBox:hover {
    border-color: #6a6a6a;
}
QSpinBox::up-button, QSpinBox::down-button {
    background-color: #3c3c3c;
    border: none;
    width: 16px;
}
QSpinBox::up-button:hover, QSpinBox::down-button:hover {
    background-color: #505050;
}
QLineEdit {
    padding: 4px 8px;
    border: 1px solid #4d4d4d;
    border-radius: 4px;
    background-color: #3c3c3c;
    color: #cccccc;
    min-height: 28px;
    max-height: 28px;
    selection-background-color: #094771;
}
QLineEdit:hover {
    border-color: #6a6a6a;
}
QLineEdit:focus {
    border-color: #007acc;
}
QLineEdit:read-only {
    background-color: #2d2d2d;
    color: #888888;
}
QScrollArea {
    border: none;
    background-color: transparent;
}
QScrollBar:vertical {
    background-color: #1e1e1e;
    width: 10px;
    margin: 0;
}
QScrollBar::handle:vertical {
    background-color: #424242;
    border-radius: 5px;
    min-height: 30px;
}
QScrollBar::handle:vertical:hover {
    background-color: #555555;
}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0;
}
QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
    background: none;
}
QRadioButton {
    color: #cccccc;
    spacing: 6px;
    background-color: transparent;
}
QRadioButton::indicator {
    width: 14px;
    height: 14px;
    border-radius: 7px;
    border: 1px solid #6a6a6a;
    background-color: #3c3c3c;
}
QRadioButton::indicator:checked {
    background-color: #007acc;
    border-color: #007acc;
}
QRadioButton::indicator:hover {
    border-color: #007acc;
}
QFrame[frameShape="4"] {
    color: #3c3c3c;
}
QLabel#flowTitle {
    font-size: 14px;
    font-weight: bold;
    color: #569cd6;
    background-color: transparent;
}
QMessageBox {
    background-color: #252526;
    color: #cccccc;
}
QMessageBox QLabel {
    color: #cccccc;
}
QMessageBox QPushButton {
    min-width: 80px;
}
"""


# ==================== 流程配置组件 ====================

class ClassifyFlowWidget(QFrame):
    """单个分类流程的配置组件"""

    def __init__(self, flow_index=1, parent=None):
        super().__init__(parent)
        self.flow_index = flow_index
        self._init_ui()

    def _init_ui(self):
        self.setFrameStyle(QFrame.Box | QFrame.Raised)
        self.setLineWidth(1)
        self.setStyleSheet("""
            ClassifyFlowWidget {
                background-color: #2d2d2d;
                border: 1px solid #3c3c3c;
                border-radius: 8px;
                margin: 4px;
            }
        """)

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(12, 10, 12, 10)
        main_layout.setSpacing(8)

        # --- 标题行 + 操作按钮 ---
        header_layout = QHBoxLayout()
        self.title_label = QLabel(f"流程 {self.flow_index}")
        self.title_label.setObjectName("flowTitle")
        self.title_label.setStyleSheet("font-size: 14px; font-weight: bold; color: #569cd6;")
        header_layout.addWidget(self.title_label)
        header_layout.addStretch()

        self.btn_up = QPushButton("↑ 上移")
        self.btn_down = QPushButton("↓ 下移")
        self.btn_add = QPushButton("＋ 增加流程")
        self.btn_add.setObjectName("successBtn")
        self.btn_delete = QPushButton("✕ 删除流程")
        self.btn_delete.setObjectName("dangerBtn")

        for btn in [self.btn_up, self.btn_down, self.btn_add, self.btn_delete]:
            btn.setFixedHeight(28)
            btn.setCursor(Qt.PointingHandCursor)
            header_layout.addWidget(btn)

        main_layout.addLayout(header_layout)

        # --- 分隔线 ---
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setStyleSheet("color: #3c3c3c;")
        main_layout.addWidget(line)

        # --- 分隔符设置 ---
        sep_layout = QHBoxLayout()
        sep_layout.addWidget(QLabel("分隔符:"))
        self.separator_input = QLineEdit()
        self.separator_input.setText("_")
        self.separator_input.setFixedWidth(80)
        self.separator_input.setPlaceholderText("如 _ - .")
        sep_layout.addWidget(self.separator_input)
        sep_layout.addSpacing(20)

        # --- 比较条件 ---
        sep_layout.addWidget(QLabel("比较条件:"))
        self.condition_combo = QComboBox()
        self.condition_combo.addItems(COMPARE_CONDITIONS)
        self.condition_combo.setFixedWidth(100)
        self.condition_combo.currentTextChanged.connect(self._on_condition_changed)
        sep_layout.addWidget(self.condition_combo)
        sep_layout.addSpacing(10)

        # --- 名字个数输入 ---
        self.count_label = QLabel("名字个数:")
        sep_layout.addWidget(self.count_label)
        self.count_spin = QSpinBox()
        self.count_spin.setRange(1, 999)
        self.count_spin.setValue(2)
        self.count_spin.setFixedWidth(70)
        sep_layout.addWidget(self.count_spin)

        # --- 范围输入（默认隐藏） ---
        self.range_label_min = QLabel("最小值:")
        self.range_spin_min = QSpinBox()
        self.range_spin_min.setRange(1, 999)
        self.range_spin_min.setValue(1)
        self.range_spin_min.setFixedWidth(70)
        self.range_label_max = QLabel("最大值:")
        self.range_spin_max = QSpinBox()
        self.range_spin_max.setRange(1, 999)
        self.range_spin_max.setValue(5)
        self.range_spin_max.setFixedWidth(70)

        sep_layout.addWidget(self.range_label_min)
        sep_layout.addWidget(self.range_spin_min)
        sep_layout.addWidget(self.range_label_max)
        sep_layout.addWidget(self.range_spin_max)

        self.range_label_min.hide()
        self.range_spin_min.hide()
        self.range_label_max.hide()
        self.range_spin_max.hide()

        sep_layout.addStretch()
        main_layout.addLayout(sep_layout)

        # --- 文件类型选择 ---
        type_layout = QHBoxLayout()
        type_layout.addWidget(QLabel("文件类型:"))
        self.type_combo = QComboBox()
        self.type_combo.addItems(FILE_TYPE_MAP.keys())
        self.type_combo.setFixedWidth(140)
        self.type_combo.currentTextChanged.connect(self._on_type_changed)
        type_layout.addWidget(self.type_combo)
        type_layout.addSpacing(10)

        self.ext_display = QLineEdit()
        self.ext_display.setReadOnly(True)
        self.ext_display.setPlaceholderText("文件后缀列表")
        self.ext_display.setMinimumWidth(200)
        self.ext_display.setStyleSheet("background-color: #2d2d2d; color: #888888;")
        type_layout.addWidget(self.ext_display, 1)

        type_layout.addSpacing(10)
        self.custom_ext_label = QLabel("自定义后缀:")
        self.custom_ext_input = QLineEdit()
        self.custom_ext_input.setPlaceholderText("如 .txt,.log;.dat")
        self.custom_ext_input.setFixedWidth(200)
        self.custom_ext_label.hide()
        self.custom_ext_input.hide()
        type_layout.addWidget(self.custom_ext_label)
        type_layout.addWidget(self.custom_ext_input)

        type_layout.addStretch()
        main_layout.addLayout(type_layout)

        # 初始化显示
        self._on_type_changed(self.type_combo.currentText())

    def _on_condition_changed(self, text):
        """切换比较条件时更新UI"""
        is_range = (text == "范围内")
        self.count_label.setVisible(not is_range)
        self.count_spin.setVisible(not is_range)
        self.range_label_min.setVisible(is_range)
        self.range_spin_min.setVisible(is_range)
        self.range_label_max.setVisible(is_range)
        self.range_spin_max.setVisible(is_range)

    def _on_type_changed(self, text):
        """切换文件类型时更新显示"""
        is_custom = (text == "自定义类型")
        self.custom_ext_label.setVisible(is_custom)
        self.custom_ext_input.setVisible(is_custom)

        if text in FILE_TYPE_MAP and not is_custom:
            exts = FILE_TYPE_MAP[text]
            if exts == ["*"]:
                self.ext_display.setText("所有文件类型")
            else:
                self.ext_display.setText(", ".join(exts))
        elif is_custom:
            self.ext_display.setText("请在右侧输入自定义后缀")
        else:
            self.ext_display.setText("")

    def set_flow_index(self, index):
        """更新流程编号"""
        self.flow_index = index
        self.title_label.setText(f"流程 {self.flow_index}")

    def get_config(self):
        """获取当前流程的配置"""
        config = {
            "separator": self.separator_input.text() or "_",
            "condition": self.condition_combo.currentText(),
        }
        if config["condition"] == "范围内":
            config["min_count"] = self.range_spin_min.value()
            config["max_count"] = self.range_spin_max.value()
        else:
            config["count"] = self.count_spin.value()

        # 文件类型
        type_name = self.type_combo.currentText()
        if type_name == "自定义类型":
            raw = self.custom_ext_input.text()
            exts = [e.strip() for e in raw.replace(";", ",").split(",") if e.strip()]
            exts = [e if e.startswith(".") else f".{e}" for e in exts]
            config["extensions"] = exts
        elif type_name == "全部文件":
            config["extensions"] = ["*"]
        else:
            config["extensions"] = FILE_TYPE_MAP.get(type_name, ["*"])

        return config


# ==================== 主窗口 ====================

class MainWindow(QMainWindow):
    """主窗口"""

    def _show_msg(self, title, text, icon=QMessageBox.Information):
        """显示中文按钮的消息弹窗"""
        msg = QMessageBox(self)
        msg.setWindowTitle(title)
        msg.setText(text)
        msg.setIcon(icon)
        msg.addButton("确定", QMessageBox.AcceptRole)
        msg.exec_()

    def __init__(self, arrow_path=None):
        super().__init__()
        self.arrow_path = arrow_path
        self.flow_widgets = []
        self._init_ui()
        self._add_flow()  # 默认1个流程

    def _init_ui(self):
        self.setWindowTitle("文件按名字个数分类工具")
        self.setMinimumSize(1100, 700)
        self.resize(1200, 780)
        style = STYLE_SHEET
        if self.arrow_path:
            style = style.replace("ARROW_PATH_PLACEHOLDER", self.arrow_path)
        self.setStyleSheet(style)

        central = QWidget()
        self.setCentralWidget(central)
        root_layout = QHBoxLayout(central)
        root_layout.setContentsMargins(16, 12, 16, 12)
        root_layout.setSpacing(16)

        # ========== 左侧：全局设置 ==========
        left_panel = QVBoxLayout()
        left_panel.setSpacing(6)
        left_panel.setContentsMargins(0, 0, 0, 0)

        # --- 源文件夹 ---
        src_group = QGroupBox("源文件夹")
        src_lay = QHBoxLayout(src_group)
        self.src_folder_input = QLineEdit()
        self.src_folder_input.setPlaceholderText("请选择要分类的文件夹...")
        src_btn = QPushButton("浏览...")
        src_btn.clicked.connect(self._browse_src_folder)
        src_lay.addWidget(self.src_folder_input, 1)
        src_lay.addWidget(src_btn)
        left_panel.addWidget(src_group)

        # --- 目标文件夹 ---
        dst_group = QGroupBox("目标文件夹")
        dst_lay = QVBoxLayout(dst_group)
        self.dst_same_radio = QRadioButton("与源文件夹相同")
        self.dst_custom_radio = QRadioButton("手动选择")
        self.dst_same_radio.setChecked(True)
        dst_btn_group = QButtonGroup(self)
        dst_btn_group.addButton(self.dst_same_radio)
        dst_btn_group.addButton(self.dst_custom_radio)

        dst_radio_lay = QHBoxLayout()
        dst_radio_lay.addWidget(self.dst_same_radio)
        dst_radio_lay.addWidget(self.dst_custom_radio)
        dst_radio_lay.addStretch()
        dst_lay.addLayout(dst_radio_lay)

        dst_path_lay = QHBoxLayout()
        self.dst_folder_input = QLineEdit()
        self.dst_folder_input.setPlaceholderText("目标文件夹路径...")
        self.dst_folder_input.setEnabled(False)
        self.dst_browse_btn = QPushButton("浏览...")
        self.dst_browse_btn.setEnabled(False)
        self.dst_browse_btn.clicked.connect(self._browse_dst_folder)
        dst_path_lay.addWidget(self.dst_folder_input, 1)
        dst_path_lay.addWidget(self.dst_browse_btn)
        dst_lay.addLayout(dst_path_lay)

        self.dst_custom_radio.toggled.connect(self._on_dst_toggle)
        left_panel.addWidget(dst_group)

        # --- 文件操作方式 ---
        op_group = QGroupBox("文件操作方式")
        op_lay = QHBoxLayout(op_group)
        self.op_move_radio = QRadioButton("移动文件")
        self.op_copy_radio = QRadioButton("复制文件")
        self.op_move_radio.setChecked(True)
        op_btn_group = QButtonGroup(self)
        op_btn_group.addButton(self.op_move_radio)
        op_btn_group.addButton(self.op_copy_radio)
        op_lay.addWidget(self.op_move_radio)
        op_lay.addWidget(self.op_copy_radio)
        op_lay.addStretch()
        left_panel.addWidget(op_group)

        # --- 文件夹命名格式 ---
        name_group = QGroupBox("分类文件夹命名格式")
        name_lay = QVBoxLayout(name_group)
        self.folder_name_combo = QComboBox()
        self.folder_name_combo.addItems(FOLDER_NAME_FORMATS)
        self.folder_name_combo.setEditable(True)
        name_lay.addWidget(self.folder_name_combo)
        hint = QLabel("可用变量: {count}=名字个数, {condition}=条件描述")
        hint.setStyleSheet("color: #6a9955; font-size: 11px;")
        name_lay.addWidget(hint)
        left_panel.addWidget(name_group)

        # --- 全局操作按钮 ---
        action_group = QGroupBox("操作")
        action_lay = QVBoxLayout(action_group)
        action_lay.setSpacing(8)

        self.btn_run = QPushButton("▶ 开始分类")
        self.btn_run.setObjectName("primaryBtn")
        self.btn_run.setFixedHeight(40)
        self.btn_run.setFont(QFont("", 13, QFont.Bold))
        self.btn_run.setCursor(Qt.PointingHandCursor)
        self.btn_run.clicked.connect(self._run_classify)
        action_lay.addWidget(self.btn_run)

        self.btn_add_flow_global = QPushButton("＋ 添加流程")
        self.btn_add_flow_global.setObjectName("successBtn")
        self.btn_add_flow_global.setFixedHeight(34)
        self.btn_add_flow_global.setCursor(Qt.PointingHandCursor)
        self.btn_add_flow_global.clicked.connect(self._add_flow)
        action_lay.addWidget(self.btn_add_flow_global)

        self.btn_delete_all = QPushButton("删除全部流程")
        self.btn_delete_all.setObjectName("dangerBtn")
        self.btn_delete_all.setFixedHeight(34)
        self.btn_delete_all.setCursor(Qt.PointingHandCursor)
        self.btn_delete_all.clicked.connect(self._delete_all_flows)
        action_lay.addWidget(self.btn_delete_all)

        left_panel.addWidget(action_group)

        # --- 状态信息 ---
        self.status_label = QLabel("就绪")
        self.status_label.setStyleSheet("color: #858585; padding: 4px; font-size: 12px; background-color: #007acc; color: #ffffff; border-radius: 3px;")
        left_panel.addWidget(self.status_label)

        left_panel.addStretch()

        left_container = QWidget()
        left_container.setLayout(left_panel)
        left_container.setFixedWidth(360)
        root_layout.addWidget(left_container)

        # ========== 右侧：流程配置区域（可滚动） ==========
        right_group = QGroupBox("分类流程配置")
        right_group_lay = QVBoxLayout(right_group)
        right_group_lay.setContentsMargins(6, 16, 6, 6)

        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)

        self.flow_container = QWidget()
        self.flow_layout = QVBoxLayout(self.flow_container)
        self.flow_layout.setContentsMargins(4, 4, 4, 4)
        self.flow_layout.setSpacing(10)
        self.flow_layout.addStretch()

        self.scroll_area.setWidget(self.flow_container)
        right_group_lay.addWidget(self.scroll_area)
        root_layout.addWidget(right_group, 1)

    # ==================== 文件夹浏览 ====================

    def _browse_src_folder(self):
        folder = QFileDialog.getExistingDirectory(self, "选择源文件夹")
        if folder:
            self.src_folder_input.setText(folder)

    def _browse_dst_folder(self):
        folder = QFileDialog.getExistingDirectory(self, "选择目标文件夹")
        if folder:
            self.dst_folder_input.setText(folder)

    def _on_dst_toggle(self, checked):
        self.dst_folder_input.setEnabled(checked)
        self.dst_browse_btn.setEnabled(checked)

    # ==================== 流程管理 ====================

    def _add_flow(self, after_index=None):
        """添加一个新流程"""
        flow = ClassifyFlowWidget(flow_index=len(self.flow_widgets) + 1)
        flow.btn_add.clicked.connect(lambda: self._add_flow_after(flow))
        flow.btn_delete.clicked.connect(lambda: self._delete_flow(flow))
        flow.btn_up.clicked.connect(lambda: self._move_flow(flow, -1))
        flow.btn_down.clicked.connect(lambda: self._move_flow(flow, 1))

        if after_index is not None and 0 <= after_index < len(self.flow_widgets):
            insert_pos = after_index + 1
            self.flow_widgets.insert(insert_pos, flow)
            self.flow_layout.insertWidget(insert_pos, flow)
        else:
            self.flow_widgets.append(flow)
            # 插入到 stretch 之前
            self.flow_layout.insertWidget(self.flow_layout.count() - 1, flow)

        self._refresh_flow_indices()

    def _add_flow_after(self, flow_widget):
        """在指定流程后面添加新流程"""
        idx = self.flow_widgets.index(flow_widget)
        self._add_flow(after_index=idx)

    def _delete_flow(self, flow_widget):
        """删除指定流程"""
        if len(self.flow_widgets) <= 1:
            self._show_msg("提示", "至少需要保留一个分类流程。", QMessageBox.Warning)
            return
        self.flow_widgets.remove(flow_widget)
        self.flow_layout.removeWidget(flow_widget)
        flow_widget.deleteLater()
        self._refresh_flow_indices()

    def _delete_all_flows(self):
        """删除全部流程"""
        if not self.flow_widgets:
            return
        msg = QMessageBox(self)
        msg.setWindowTitle("确认")
        msg.setText("确定要删除全部分类流程吗？\n（将保留一个默认流程）")
        msg.setIcon(QMessageBox.Question)
        btn_yes = msg.addButton("确定", QMessageBox.YesRole)
        btn_no = msg.addButton("取消", QMessageBox.NoRole)
        msg.setDefaultButton(btn_no)
        msg.exec_()
        if msg.clickedButton() == btn_yes:
            for fw in self.flow_widgets[:]:
                self.flow_layout.removeWidget(fw)
                fw.deleteLater()
            self.flow_widgets.clear()
            self._add_flow()  # 保留至少一个

    def _move_flow(self, flow_widget, direction):
        """移动流程 direction: -1=上移, 1=下移"""
        idx = self.flow_widgets.index(flow_widget)
        new_idx = idx + direction
        if new_idx < 0 or new_idx >= len(self.flow_widgets):
            return
        # 交换
        self.flow_widgets[idx], self.flow_widgets[new_idx] = \
            self.flow_widgets[new_idx], self.flow_widgets[idx]
        # 重新排列布局
        for i, fw in enumerate(self.flow_widgets):
            self.flow_layout.removeWidget(fw)
        for i, fw in enumerate(self.flow_widgets):
            self.flow_layout.insertWidget(i, fw)
        self._refresh_flow_indices()

    def _refresh_flow_indices(self):
        """刷新所有流程的编号"""
        for i, fw in enumerate(self.flow_widgets):
            fw.set_flow_index(i + 1)
        self.status_label.setText(f"当前共 {len(self.flow_widgets)} 个分类流程")

    # ==================== 核心分类逻辑 ====================

    def _run_classify(self):
        """执行分类"""
        src_folder = self.src_folder_input.text().strip()
        if not src_folder or not os.path.isdir(src_folder):
            self._show_msg("错误", "请选择有效的源文件夹。", QMessageBox.Warning)
            return

        if self.dst_same_radio.isChecked():
            dst_folder = src_folder
        else:
            dst_folder = self.dst_folder_input.text().strip()
            if not dst_folder:
                self._show_msg("错误", "请选择目标文件夹。", QMessageBox.Warning)
                return

        is_move = self.op_move_radio.isChecked()
        folder_fmt = self.folder_name_combo.currentText()

        if not self.flow_widgets:
            self._show_msg("错误", "请至少添加一个分类流程。", QMessageBox.Warning)
            return

        total_processed = 0
        processed_files = set()  # 跟踪已处理的文件，避免重复

        try:
            all_files = [
                f for f in os.listdir(src_folder)
                if os.path.isfile(os.path.join(src_folder, f))
            ]
        except Exception as e:
            self._show_msg("错误", f"读取源文件夹失败:\n{e}", QMessageBox.Critical)
            return

        for flow_widget in self.flow_widgets:
            config = flow_widget.get_config()
            separator = config["separator"]
            condition = config["condition"]
            extensions = config["extensions"]

            for filename in all_files:
                if filename in processed_files:
                    continue

                filepath = os.path.join(src_folder, filename)

                # 检查文件类型
                file_ext = os.path.splitext(filename)[1].lower()
                type_match = False
                if extensions == ["*"]:
                    type_match = True
                else:
                    for ext in extensions:
                        if file_ext == ext.lower():
                            type_match = True
                            break
                if not type_match:
                    continue

                # 生成目标文件夹名（先用文件名前缀计算）
                name_without_ext = os.path.splitext(filename)[0]
                parts = name_without_ext.split(separator)
                name_count = len(parts)

                # 判断条件
                match = False
                condition_desc = ""
                if condition == "等于":
                    target = config["count"]
                    match = (name_count == target)
                    condition_desc = f"等于{target}"
                elif condition == "大于":
                    target = config["count"]
                    match = (name_count > target)
                    condition_desc = f"大于{target}"
                elif condition == "小于":
                    target = config["count"]
                    match = (name_count < target)
                    condition_desc = f"小于{target}"
                elif condition == "范围内":
                    min_c = config["min_count"]
                    max_c = config["max_count"]
                    match = (min_c <= name_count <= max_c)
                    condition_desc = f"{min_c}到{max_c}"

                if not match:
                    continue

                # 生成目标文件夹名
                try:
                    folder_name = folder_fmt.format(
                        count=name_count,
                        condition=condition_desc
                    )
                except (KeyError, IndexError):
                    folder_name = f"{name_count}个名字"

                target_dir = os.path.join(dst_folder, folder_name)
                os.makedirs(target_dir, exist_ok=True)

                target_path = os.path.join(target_dir, filename)
                # 处理同名文件
                if os.path.exists(target_path):
                    base, ext = os.path.splitext(filename)
                    counter = 1
                    while os.path.exists(target_path):
                        target_path = os.path.join(target_dir, f"{base}_{counter}{ext}")
                        counter += 1

                try:
                    if is_move:
                        shutil.move(filepath, target_path)
                    else:
                        shutil.copy2(filepath, target_path)
                    processed_files.add(filename)
                    total_processed += 1
                except Exception as e:
                    self._show_msg("警告", f"处理文件 {filename} 时出错:\n{e}", QMessageBox.Warning)

        op_text = "移动" if is_move else "复制"
        self.status_label.setText(f"分类完成！共{op_text}了 {total_processed} 个文件")
        self._show_msg("完成", f"分类完成！\n共{op_text}了 {total_processed} 个文件。")


# ==================== 入口 ====================

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    arrow_path = _create_arrow_icon()
    window = MainWindow(arrow_path)
    window.show()
    sys.exit(app.exec_())
