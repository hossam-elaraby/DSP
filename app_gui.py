# import os
# import sys
# import math
# from typing import Dict, List, Optional, Any

# from PyQt6.QtCore import Qt
# from PyQt6.QtGui import QColor
# from PyQt6.QtWidgets import (
#     QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
#     QGridLayout, QLabel, QPushButton, QComboBox, QSpinBox, QDoubleSpinBox,
#     QCheckBox, QTableWidget, QTableWidgetItem, QHeaderView, QFileDialog,
#     QMessageBox, QFrame, QTextEdit, QSplitter, QScrollArea, QTabWidget,
#     QListWidget, QListWidgetItem, QDialog, QFormLayout, QDialogButtonBox,
#     QMenu, QRadioButton
# )

# import matplotlib
# matplotlib.use('QtAgg')
# from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
# from matplotlib.figure import Figure
# from matplotlib.ticker import MaxNLocator
# from reader import find_file_ci

# from signal_model import Signal, read_signal_from_file, write_signal_to_file
# from algorithm import (
#     get_registered_algorithms, DSPAlgorithm, AlgorithmParam,
#     generate_signal, continuous_curve
# )
# from test_runner import run_all_lab_tests, run_lab1_tests, run_lab3_tests



# COLOR_SIG1 = "#2563eb"
# COLOR_SIG2 = "#ea580c"
# COLOR_SIG3 = "#8b5cf6"
# COLOR_SIG4 = "#0891b2"
# COLOR_SIG5 = "#d97706"
# COLOR_RESULT = "#16a34a"

# PALETTE = [COLOR_SIG1, COLOR_SIG2, COLOR_SIG3, COLOR_SIG4, COLOR_SIG5]
# MARKERS = ['o', 's', 'D', 'v', '^', 'p', '*']


# QSS_STYLE = """
# QMainWindow {
#     background-color: #f8fafc;
# }
# QWidget {
#     font-family: 'Segoe UI', Arial, sans-serif;
#     color: #1e293b;
#     font-size: 13px;
# }
# QFrame[class="CardWidget"] {
#     background-color: #ffffff;
#     border: 1px solid #e2e8f0;
#     border-radius: 8px;
# }
# QLabel[class="CardHeader"] {
#     font-size: 14px;
#     font-weight: 700;
#     color: #0f172a;
# }
# QTabWidget::pane {
#     border: none;
#     background: transparent;
# }
# QTabBar::tab {
#     background: #f1f5f9;
#     color: #475569;
#     font-weight: 600;
#     font-size: 13px;
#     padding: 7px 20px;
#     border: 1px solid #cbd5e1;
#     border-bottom: none;
#     border-top-left-radius: 6px;
#     border-top-right-radius: 6px;
#     margin-right: 4px;
# }
# QTabBar::tab:selected {
#     background: #ffffff;
#     color: #2563eb;
#     border-bottom: 2px solid #2563eb;
# }
# QTabBar::tab:hover {
#     background: #e2e8f0;
# }
# QPushButton#GenerateSignalButton {
#     background-color: #f1f5f9;
#     color: #475569;
#     border: 1px solid #cbd5e1;
#     border-bottom: none;
#     border-top-left-radius: 6px;
#     border-top-right-radius: 6px;
#     padding: 7px 20px;
#     margin-left: 4px;
#     font-size: 13px;
#     font-weight: 600;
# }
# QPushButton#GenerateSignalButton:hover {
#     background-color: #e2e8f0;
# }
# QTableWidget {
#     background-color: #ffffff;
#     border: 1px solid #e2e8f0;
#     gridline-color: #f1f5f9;
#     border-radius: 4px;
#     font-size: 12px;
# }
# QTableWidget::item {
#     padding: 4px;
# }
# QTableWidget::item:selected {
#     background-color: #eff6ff;
#     color: #1d4ed8;
# }
# QHeaderView::section {
#     background-color: #f8fafc;
#     color: #475569;
#     font-weight: 600;
#     border: none;
#     border-bottom: 1px solid #e2e8f0;
#     padding: 5px;
#     font-size: 12px;
# }
# QListWidget {
#     background-color: #ffffff;
#     border: 1px solid #cbd5e1;
#     border-radius: 5px;
#     padding: 2px;
#     font-size: 11px;
# }
# QListWidget::item {
#     padding: 3px 5px;
#     border-radius: 3px;
# }
# QListWidget::item:selected {
#     background-color: #eff6ff;
#     color: #1d4ed8;
# }
# QComboBox, QSpinBox, QDoubleSpinBox, QLineEdit {
#     background-color: #ffffff;
#     border: 1px solid #cbd5e1;
#     border-radius: 5px;
#     padding: 4px 8px;
#     color: #0f172a;
#     font-size: 12px;
# }
# QComboBox:focus, QSpinBox:focus, QDoubleSpinBox:focus, QLineEdit:focus {
#     border: 1px solid #2563eb;
# }
# QPushButton {
#     background-color: #ffffff;
#     border: 1px solid #cbd5e1;
#     border-radius: 5px;
#     padding: 5px 12px;
#     font-weight: 600;
#     color: #334155;
#     font-size: 12px;
# }
# QPushButton:hover {
#     background-color: #f1f5f9;
# }
# QPushButton:disabled {
#     background-color: #f8fafc;
#     color: #94a3b8;
#     border-color: #e2e8f0;
# }
# #PrimaryButton {
#     background-color: #2563eb;
#     color: #ffffff;
#     border: 1px solid #1d4ed8;
#     padding: 8px 16px;
#     font-size: 13px;
#     font-weight: 700;
#     border-radius: 6px;
# }
# #PrimaryButton:hover {
#     background-color: #1d4ed8;
# }
# #DangerButton {
#     background-color: #fff1f2;
#     color: #e11d48;
#     border: 1px solid #fecdd3;
# }
# #DangerButton:hover {
#     background-color: #ffe4e6;
# }
# #DangerButton:disabled {
#     background-color: #f8fafc;
#     color: #cbd5e1;
#     border-color: #e2e8f0;
# }
# #StatusBadge {
#     background-color: #f1f5f9;
#     color: #334155;
#     border: 1px solid #cbd5e1;
#     border-radius: 4px;
#     padding: 4px 8px;
#     font-weight: 600;
#     font-size: 12px;
# }
# #ActiveSignalBanner {
#     background-color: #eff6ff;
#     border: 1px solid #bfdbfe;
#     border-radius: 5px;
#     padding: 6px 10px;
#     font-weight: 600;
#     color: #1d4ed8;
#     font-size: 12px;
# }
# #SignalsContainerBox, #ParamContainerBox {
#     background-color: #f8fafc;
#     border: 1px solid #cbd5e1;
#     border-radius: 6px;
# }
# QSplitter::handle:vertical {
#     background-color: #e2e8f0;
#     height: 4px;
#     border-radius: 2px;
# }
# QSplitter::handle:vertical:hover {
#     background-color: #3b82f6;
# }
# QScrollBar:vertical {
#     border: none;
#     background: #f1f5f9;
#     width: 6px;
#     border-radius: 3px;
#     margin: 0px;
# }
# QScrollBar::handle:vertical {
#     background: #cbd5e1;
#     min-height: 20px;
#     border-radius: 3px;
# }
# QScrollBar::handle:vertical:hover {
#     background: #94a3b8;
# }
# QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
#     height: 0px;
# }
# QScrollBar:horizontal {
#     border: none;
#     background: #f1f5f9;
#     height: 6px;
#     border-radius: 3px;
#     margin: 0px;
# }
# QScrollBar::handle:horizontal {
#     background: #cbd5e1;
#     min-width: 20px;
#     border-radius: 3px;
# }
# QScrollBar::handle:horizontal:hover {
#     background: #94a3b8;
# }
# QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
#     width: 0px;
# }
# """


# class SignalCanvas(FigureCanvas):
#     def __init__(self, parent=None):
#         self.fig = Figure(figsize=(8, 3.2), dpi=100, facecolor='#ffffff')
#         self.ax = self.fig.add_subplot(111)
#         super().__init__(self.fig)
#         self.setParent(parent)
#         self.show_stems = True
#         self.show_lines = True
#         self.show_grid = True
#         self.continuous = False
#         self.fig.tight_layout(pad=2.0)
#         self.setMinimumHeight(200)

#     @staticmethod
#     def _x(sig):
#         """Time axis (seconds) when the signal has a sampling frequency, else sample index."""
#         return sig.indices / sig.fs if sig.fs else sig.indices

#     def plot_signals(self, visible_signals: List[Signal], result_signal: Optional[Signal] = None, show_result: bool = True):
#         self.ax.clear()
#         self.ax.set_facecolor('#ffffff')

#         if self.show_grid:
#             self.ax.grid(True, linestyle='-', color='#f1f5f9', linewidth=1.0)
#             self.ax.axhline(0, color='#cbd5e1', linewidth=1.0, linestyle='--')

#         for idx, sig in enumerate(visible_signals):
#             if sig.n_samples == 0:
#                 continue

#             color = PALETTE[idx % len(PALETTE)]
#             marker = MARKERS[idx % len(MARKERS)]
#             label = f"{sig.name} ({sig.alias})"

#             if self.show_stems:
#                 markerline, stemlines, _ = self.ax.stem(
#                     self._x(sig), sig.samples,
#                     linefmt=color, markerfmt=marker, basefmt=" "
#                 )
#                 markerline.set_markerfacecolor(color)
#                 markerline.set_markeredgecolor(color)
#                 markerline.set_markersize(5)
#                 stemlines.set_linewidth(1.0)
#                 stemlines.set_alpha(0.65)
#                 markerline.set_label(label if not self.show_lines else "_nolegend_")

#             if self.show_lines:
#                 if self.continuous and sig.params:
#                     t, y = continuous_curve(sig)
#                     self.ax.plot(t, y, color=color, linewidth=1.5, label=label)
#                 else:
#                     self.ax.plot(
#                         self._x(sig), sig.samples,
#                         color=color, marker=None if self.continuous else marker,
#                         markersize=5, linewidth=1.2, label=label
#                     )

#         if show_result and result_signal is not None and result_signal.n_samples > 0:
#             res_color = COLOR_RESULT
#             res_marker = '^'
#             res_label = f"{result_signal.name}"

#             if self.show_stems:
#                 markerline, stemlines, _ = self.ax.stem(
#                     self._x(result_signal), result_signal.samples,
#                     linefmt=res_color, markerfmt=res_marker, basefmt=" "
#                 )
#                 markerline.set_markerfacecolor(res_color)
#                 markerline.set_markeredgecolor(res_color)
#                 markerline.set_markersize(6)
#                 stemlines.set_linewidth(1.2)
#                 stemlines.set_alpha(0.75)
#                 markerline.set_label(res_label if not self.show_lines else "_nolegend_")

#             if self.show_lines:
#                 self.ax.plot(
#                     self._x(result_signal), result_signal.samples,
#                     color=res_color,
#                     marker=None if self.continuous else res_marker,
#                     markersize=6, linewidth=1.5, linestyle='-', label=res_label
#                 )

#         timed = any(s.fs for s in visible_signals) or bool(
#             show_result and result_signal is not None and result_signal.fs
#         )
#         self.ax.set_xlabel("Time (s)" if timed else "Sample Index",
#                            fontsize=10, fontweight='bold', color='#334155')
#         self.ax.set_ylabel("Amplitude", fontsize=10, fontweight='bold', color='#334155')
#         self.ax.tick_params(colors='#475569', labelsize=9)
#         if not timed:
#             self.ax.xaxis.set_major_locator(MaxNLocator(integer=True))

#         for spine in self.ax.spines.values():
#             spine.set_color('#cbd5e1')
#             spine.set_linewidth(0.8)

#         handles, labels = self.ax.get_legend_handles_labels()
#         if labels:
#             self.ax.legend(loc='upper right', frameon=True, facecolor='#ffffff', edgecolor='#e2e8f0', fontsize=9)

#         self.fig.tight_layout(pad=1.8)
#         self.draw()



# class GenerateSignalDialog(QDialog):
#     def __init__(self, kind, parent=None):
#         super().__init__(parent)

#         self.kind = kind
#         self.setWindowTitle(
#             "Generate Sine Wave" if kind == "sin"
#             else "Generate Cosine Wave"
#         )

#         self.setStyleSheet("""
#             QDialog {
#                 background-color: #1e293b;
#                 color: white;
#             }
#             QLabel {
#                 color: white;
#             }
#             QDoubleSpinBox, QComboBox {
#                 background-color: #334155;
#                 color: white;
#                 border: 1px solid #64748b;
#                 border-radius: 5px;
#                 padding: 4px 8px;
#             }
#             QPushButton {
#                 background-color: #334155;
#                 color: white;
#                 border: 1px solid #64748b;
#                 border-radius: 5px;
#                 padding: 5px 12px;
#             }
#             QPushButton:hover {
#                 background-color: #475569;
#             }
#         """)

#         def spin(lo, hi, val, step, decimals=3):
#             s = QDoubleSpinBox()
#             s.setRange(lo, hi)
#             s.setDecimals(decimals)
#             s.setSingleStep(step)
#             s.setValue(val)
#             return s

#         self.amp = spin(-10000, 10000, 1.0, 0.5)
#         self.theta = spin(-100, 100, 0.0, 0.1)
#         self.freq = spin(0.001, 100000, 5.0, 1.0)
#         self.fs = spin(0.001, 1000000, 100.0, 10.0)

#         # Choose how the signal length is specified.
#         self.duration_mode = QComboBox()
#         self.duration_mode.addItems([
#             "Duration (seconds)",
#             "Number of periods"
#         ])

#         self.dur = spin(0.001, 1000, 1.0, 0.5)
#         self.periods = spin(0.001, 100000, 4.0, 1.0)

#         self.calculated_duration = QLabel()

#         form = QFormLayout(self)
#         form.addRow("Amplitude (A):", self.amp)
#         form.addRow("Phase shift θ (radians):", self.theta)
#         form.addRow("Analog frequency (Hz):", self.freq)
#         form.addRow("Sampling frequency (Hz):", self.fs)
#         form.addRow("Signal length input:", self.duration_mode)
#         form.addRow("Duration (s):", self.dur)
#         form.addRow("Number of periods:", self.periods)
#         form.addRow("Calculated duration:", self.calculated_duration)

#         self.duration_mode.currentIndexChanged.connect(
#             self._update_length_mode
#         )
#         self.freq.valueChanged.connect(self._update_calculated_duration)
#         self.dur.valueChanged.connect(self._update_calculated_duration)
#         self.periods.valueChanged.connect(self._update_calculated_duration)

#         buttons = QDialogButtonBox(
#             QDialogButtonBox.StandardButton.Ok |
#             QDialogButtonBox.StandardButton.Cancel
#         )
#         buttons.accepted.connect(self._try_accept)
#         buttons.rejected.connect(self.reject)
#         form.addRow(buttons)

#         self._update_length_mode()

#     def _update_length_mode(self, *_):
#         use_duration = self.duration_mode.currentIndex() == 0

#         self.dur.setEnabled(use_duration)
#         self.periods.setEnabled(not use_duration)

#         self._update_calculated_duration()

#     def _update_calculated_duration(self, *_):
#         if self.duration_mode.currentIndex() == 0:
#             duration = self.dur.value()
#             periods = duration * self.freq.value()
#             self.calculated_duration.setText(
#                 f"{duration:.6g} s ({periods:.4g} periods)"
#             )
#         else:
#             duration = self.periods.value() / self.freq.value()
#             self.calculated_duration.setText(
#                 f"{duration:.6g} s"
#             )

#     def _try_accept(self):
#         if self.fs.value() < 2 * self.freq.value():
#             QMessageBox.warning(
#                 self,
#                 "Sampling Theorem Violated",
#                 f"fs must be at least 2 x f.\n"
#                 f"Minimum fs for f = {self.freq.value()} Hz is "
#                 f"{2 * self.freq.value()} Hz."
#             )
#             return

#         duration = self._get_duration()
#         n_samples = round(self.fs.value() * duration)

#         if n_samples < 1 or n_samples > 200_000:
#             QMessageBox.warning(
#                 self,
#                 "Invalid Signal Length",
#                 "The generated signal must contain between "
#                 "1 and 200,000 samples. Adjust the duration, "
#                 "number of periods, or sampling frequency."
#             )
#             return

#         self.accept()

#     def _get_duration(self):
#         if self.duration_mode.currentIndex() == 0:
#             return self.dur.value()

#         return self.periods.value() / self.freq.value()

#     def values(self):
#         return (
#             self.kind,
#             self.amp.value(),
#             self.theta.value(),
#             self.freq.value(),
#             self.fs.value(),
#             self._get_duration()
#         )

# class DSPMainWindow(QMainWindow):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("DSP Signal Processing Tool")
#         self.resize(1140, 780)
#         self.setMinimumSize(920, 600)

#         self.signals: List[Signal] = []
#         self.result_signal: Optional[Signal] = None
#         self.show_result: bool = True
#         self.active_signal_name: Optional[str] = None

#         self.registered_algorithms: List[DSPAlgorithm] = get_registered_algorithms()
#         self.signal_widgets: Dict[str, dict] = {}
#         self.param_inputs: Dict[str, QWidget] = {}

#         self.current_operation_name: str = "None"
#         self.procedural_steps: List[str] = []
#         self.last_test_results: List[dict] = []

#         self._init_ui()
#         self._load_initial_signals()

#     def showEvent(self, event):
#         super().showEvent(event)
#         if not getattr(self, "_ratio_applied", False):
#             self._ratio_applied = True
#             self._enforce_plot_ratio()

#     def _enforce_plot_ratio(self):
#         if hasattr(self, 'main_splitter'):
#             total_h = self.main_splitter.height()
#             if total_h > 150:
#                 h_plot = int(total_h * 0.60)
#                 self.main_splitter.setSizes([h_plot, total_h - h_plot])
#     def _load_file_dialog(self) -> Optional[Signal]:
#         path, _ = QFileDialog.getOpenFileName(
#             self, "Open Signal File", "", "Text Files (*.txt);;All Files (*)"
#         )
#         if not path:
#             return None
#         try:
#             sig = self._load_signal_file(path)
#         except Exception as e:
#             QMessageBox.critical(self, "File Load Error", f"Could not load signal file:\n{e}")
#             return None
#         self._rebuild_signals_ui()
#         self._update_views()
#         self.lbl_status_badge.setText(f"Loaded '{sig.name}' ({sig.n_samples} samples).")
#         return sig

#     @staticmethod
#     def _select_in_combo(combo: QComboBox, sig: Signal):
#         for i in range(combo.count()):
#             if combo.itemData(i) is sig:
#                 combo.setCurrentIndex(i)
#                 return

#     def _load_into_combo(self, combo: QComboBox):
#         """Load a file and select it in the given A/B combo, keeping the other one as it was."""
#         prev_a = self.combo_sig_a.currentData()
#         prev_b = self.combo_sig_b.currentData()
#         sig = self._load_file_dialog()
#         if sig is None:
#             return
#         if combo is self.combo_sig_a:
#             other, other_prev = self.combo_sig_b, prev_b
#         else:
#             other, other_prev = self.combo_sig_a, prev_a
#         self._select_in_combo(combo, sig)
#         if other_prev in self.signals:
#             self._select_in_combo(other, other_prev)

#     def _load_to_addition_list(self):
#         sig = self._load_file_dialog()
#         if sig is None:
#             return
#         already = any(self.list_addition_signals.item(i).data(Qt.ItemDataRole.UserRole) is sig
#                       for i in range(self.list_addition_signals.count()))
#         if not already:
#             item = QListWidgetItem(f"{sig.name} ({sig.alias}) - {sig.n_samples} samples")
#             item.setData(Qt.ItemDataRole.UserRole, sig)
#             self.list_addition_signals.addItem(item)
#             self._update_addition_count_label()
#     def _init_ui(self):
#         central = QWidget()
#         self.setCentralWidget(central)
#         root_layout = QVBoxLayout(central)
#         root_layout.setContentsMargins(10, 10, 10, 10)
#         root_layout.setSpacing(6)

#         self.tabs = QTabWidget()
#         root_layout.addWidget(self.tabs)

#         studio_tab = self._create_studio_tab()
#         self.tabs.addTab(studio_tab, "Main")

#         test_tab = self._create_test_tab()
#         self.tabs.addTab(test_tab, "Test")

#         gen_menu = QMenu(self)
#         gen_menu.setStyleSheet("""
#             QMenu {
#                 background-color: #1e293b;
#                 color: white;
#                 border: 1px solid #64748b;
#             }
#             QMenu::item {
#                 color: white;
#                 padding: 6px 20px;
#             }
#             QMenu::item:selected {
#                 background-color: #2563eb;
#                 color: white;
#             }
#         """)
#         act_sin = gen_menu.addAction("Sine wave")
#         act_sin.triggered.connect(lambda _: self._on_generate_signal("sin"))
#         act_cos = gen_menu.addAction("Cosine wave")
#         act_cos.triggered.connect(lambda _: self._on_generate_signal("cos"))
#         self.btn_generate_signal = QPushButton("Generate Signal")
#         self.btn_generate_signal.setObjectName("GenerateSignalButton")
#         self.btn_generate_signal.setMenu(gen_menu)
#         self.tabs.setCornerWidget(
#             self.btn_generate_signal, Qt.Corner.TopRightCorner
#         )

#     def _create_studio_tab(self) -> QWidget:
#         container = QWidget()
#         layout = QVBoxLayout(container)
#         layout.setContentsMargins(0, 0, 0, 0)
#         layout.setSpacing(0)

#         self.main_splitter = QSplitter(Qt.Orientation.Vertical)
#         self.main_splitter.setChildrenCollapsible(False)
#         self.main_splitter.setHandleWidth(5)

#         viz_card = self._create_visualization_card()
#         viz_card.setMinimumHeight(220)
#         self.main_splitter.addWidget(viz_card)

#         bottom_container = QWidget()
#         bottom_row = QHBoxLayout(bottom_container)
#         bottom_row.setContentsMargins(0, 8, 0, 0)
#         bottom_row.setSpacing(10)

#         bottom_row.addWidget(self._create_details_card(), stretch=4)
#         bottom_row.addWidget(self._create_operations_card(), stretch=6)

#         self.main_splitter.addWidget(bottom_container)
#         self.main_splitter.setStretchFactor(0, 60)
#         self.main_splitter.setStretchFactor(1, 40)

#         layout.addWidget(self.main_splitter)
#         return container

#     def _create_visualization_card(self) -> QWidget:
#         card = QFrame()
#         card.setProperty("class", "CardWidget")
#         layout = QVBoxLayout(card)
#         layout.setContentsMargins(14, 10, 14, 10)
#         layout.setSpacing(8)

#         hdr = QHBoxLayout()
#         title = QLabel("Signal Visualization")
#         title.setProperty("class", "CardHeader")
#         hdr.addWidget(title)
#         hdr.addStretch()

#         self.combo_repr = QComboBox()
#         self.combo_repr.addItems(["Discrete", "Continuous"])
#         self.combo_repr.currentTextChanged.connect(self._set_representation)
#         hdr.addWidget(self.combo_repr)

#         self.btn_stems = QPushButton("Stems: ON")
#         self.btn_stems.setCheckable(True)
#         self.btn_stems.setChecked(True)
#         self.btn_stems.clicked.connect(self._toggle_stems)
#         hdr.addWidget(self.btn_stems)

#         self.btn_lines = QPushButton("Lines: ON")
#         self.btn_lines.setCheckable(True)
#         self.btn_lines.setChecked(True)
#         self.btn_lines.clicked.connect(self._toggle_lines)
#         hdr.addWidget(self.btn_lines)

#         self.btn_grid = QPushButton("Grid: ON")
#         self.btn_grid.setCheckable(True)
#         self.btn_grid.setChecked(True)
#         self.btn_grid.clicked.connect(self._toggle_grid)
#         hdr.addWidget(self.btn_grid)

#         layout.addLayout(hdr)

#         self.canvas = SignalCanvas(self)
#         self._set_representation("Discrete")
#         layout.addWidget(self.canvas)
#         return card

#     def _set_representation(self, mode):
#         cont = (mode == "Continuous")
#         self.canvas.continuous = cont
#         self.canvas.show_stems = not cont
#         self.canvas.show_lines = cont
#         self.btn_stems.setChecked(not cont)
#         self.btn_stems.setText("Stems: OFF" if cont else "Stems: ON")
#         self.btn_lines.setChecked(cont)
#         self.btn_lines.setText("Lines: ON" if cont else "Lines: OFF")
#         if hasattr(self, "btn_save_result"):  # skip during initial UI construction
#             self._update_views()

#     def _create_details_card(self) -> QWidget:
#         card = QFrame()
#         card.setProperty("class", "CardWidget")
#         layout = QVBoxLayout(card)
#         layout.setContentsMargins(14, 12, 14, 12)
#         layout.setSpacing(8)

#         self.lbl_details_title = QLabel("Signal Details")
#         self.lbl_details_title.setProperty("class", "CardHeader")
#         layout.addWidget(self.lbl_details_title)

#         self.table_details = QTableWidget()
#         self.table_details.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
#         self.table_details.verticalHeader().setVisible(False)
#         self.table_details.setAlternatingRowColors(True)
#         layout.addWidget(self.table_details)
#         return card

#     def _create_operations_card(self) -> QWidget:
#         card = QFrame()
#         card.setProperty("class", "CardWidget")
#         card_layout = QVBoxLayout(card)
#         card_layout.setContentsMargins(10, 10, 10, 10)
#         card_layout.setSpacing(6)

#         title = QLabel("Operations")
#         title.setProperty("class", "CardHeader")
#         card_layout.addWidget(title)

#         scroll = QScrollArea()
#         scroll.setWidgetResizable(True)
#         scroll.setFrameShape(QFrame.Shape.NoFrame)
#         scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
#         scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)

#         content = QWidget()
#         layout = QVBoxLayout(content)
#         layout.setContentsMargins(2, 2, 6, 2)
#         layout.setSpacing(6)

#         lbl_signals = QLabel("Signals (Click to Select, Check to Show/Hide)")
#         lbl_signals.setStyleSheet("font-weight: 600; font-size: 12px; color: #334155; margin-bottom: 2px;")
#         layout.addWidget(lbl_signals)

#         sig_box = QFrame()
#         sig_box.setObjectName("SignalsContainerBox")
#         self.sig_box_layout = QVBoxLayout(sig_box)
#         self.sig_box_layout.setContentsMargins(6, 6, 6, 6)
#         self.sig_box_layout.setSpacing(4)

#         self.signals_scroll = QScrollArea()
#         self.signals_scroll.setWidgetResizable(True)
#         self.signals_scroll.setFrameShape(QFrame.Shape.NoFrame)
#         self.signals_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
#         self.signals_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)

#         self.signals_container = QWidget()
#         self.signals_container_layout = QVBoxLayout(self.signals_container)
#         self.signals_container_layout.setContentsMargins(0, 0, 0, 0)
#         self.signals_container_layout.setSpacing(3)
#         self.signals_container_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
#         self.signals_scroll.setWidget(self.signals_container)
#         self.signals_scroll.setMinimumHeight(65)
#         self.signals_scroll.setMaximumHeight(115)
#         self.sig_box_layout.addWidget(self.signals_scroll)

#         sig_btn_layout = QHBoxLayout()
#         btn_add = QPushButton("+ Add Signal (.txt)")
#         btn_add.clicked.connect(self._on_load_signal_clicked)
#         btn_remove = QPushButton("Remove")
#         btn_remove.setObjectName("DangerButton")
#         btn_remove.clicked.connect(self._on_remove_signal_clicked)
#         sig_btn_layout.addWidget(btn_add)
#         sig_btn_layout.addWidget(btn_remove)
#         self.sig_box_layout.addLayout(sig_btn_layout)

#         layout.addWidget(sig_box)

#         self.lbl_active_signal = QLabel("Target Signal: None")
#         self.lbl_active_signal.setObjectName("ActiveSignalBanner")
#         # layout.addWidget(self.lbl_active_signal)
#         target_row = QHBoxLayout()
#         target_row.addWidget(self.lbl_active_signal, stretch=1)
#         btn_load_target = QPushButton("Load...")
#         btn_load_target.setToolTip("Load a signal file and make it the target")
#         btn_load_target.clicked.connect(self._on_load_signal_clicked)
#         target_row.addWidget(btn_load_target)
#         layout.addLayout(target_row)

#         op_row = QHBoxLayout()
#         lbl_op = QLabel("Operation:")
#         lbl_op.setStyleSheet("font-weight: 600; color: #334155;")
#         op_row.addWidget(lbl_op)
#         self.combo_op = QComboBox()

#         for algo in self.registered_algorithms:
#             self.combo_op.addItem(algo.name, algo)

#         self.combo_op.currentIndexChanged.connect(self._on_operation_changed)
#         op_row.addWidget(self.combo_op)
#         layout.addLayout(op_row)

#         lbl_params = QLabel("Operation Parameters")
#         lbl_params.setStyleSheet("font-weight: 600; font-size: 12px; color: #334155; margin-top: 4px; margin-bottom: 2px;")
#         layout.addWidget(lbl_params)

#         self.param_box = QFrame()
#         self.param_box.setObjectName("ParamContainerBox")
#         self.param_box_layout = QVBoxLayout(self.param_box)
#         self.param_box_layout.setContentsMargins(8, 8, 8, 8)
#         self.param_box_layout.setSpacing(6)

#         self.widget_two_signals = QWidget()
#         two_layout = QGridLayout(self.widget_two_signals)
#         two_layout.setContentsMargins(0, 0, 0, 0)
#         # two_layout.addWidget(QLabel("First Signal (A):"), 0, 0)
#         # self.combo_sig_a = QComboBox()
#         # two_layout.addWidget(self.combo_sig_a, 0, 1)
#         # two_layout.addWidget(QLabel("Second Signal (B):"), 1, 0)
#         # self.combo_sig_b = QComboBox()
#         # two_layout.addWidget(self.combo_sig_b, 1, 1)
#         # self.param_box_layout.addWidget(self.widget_two_signals)
#         two_layout.addWidget(QLabel("First Signal (A):"), 0, 0)
#         self.combo_sig_a = QComboBox()
#         two_layout.addWidget(self.combo_sig_a, 0, 1)
#         btn_load_a = QPushButton("Load...")
#         btn_load_a.clicked.connect(lambda: self._load_into_combo(self.combo_sig_a))
#         two_layout.addWidget(btn_load_a, 0, 2)

#         two_layout.addWidget(QLabel("Second Signal (B):"), 1, 0)
#         self.combo_sig_b = QComboBox()
#         two_layout.addWidget(self.combo_sig_b, 1, 1)
#         btn_load_b = QPushButton("Load...")
#         btn_load_b.clicked.connect(lambda: self._load_into_combo(self.combo_sig_b))
#         two_layout.addWidget(btn_load_b, 1, 2)
#         self.widget_addition_signals = QWidget()
#         add_layout = QVBoxLayout(self.widget_addition_signals)
#         add_layout.setContentsMargins(0, 0, 0, 0)
#         add_layout.setSpacing(4)

#         lbl_add_title = QLabel("Signals to Add:")
#         lbl_add_title.setStyleSheet("font-weight: 600; font-size: 11px; color: #334155;")
#         add_layout.addWidget(lbl_add_title)

#         add_input_row = QHBoxLayout()
#         self.combo_add_signal = QComboBox()
#         self.btn_add_to_sum = QPushButton("+ Add")
#         self.btn_add_to_sum.clicked.connect(self._on_add_signal_to_addition_list)
#         self.btn_add_all_to_sum = QPushButton("Add All")
#         self.btn_add_all_to_sum.clicked.connect(self._add_all_to_addition_list)
#         add_input_row.addWidget(self.combo_add_signal, stretch=1)
#         add_input_row.addWidget(self.btn_add_to_sum)
#         add_input_row.addWidget(self.btn_add_all_to_sum)
#         add_layout.addLayout(add_input_row)

#         self.list_addition_signals = QListWidget()
#         self.list_addition_signals.setMinimumHeight(65)
#         self.list_addition_signals.setMaximumHeight(85)
#         self.list_addition_signals.itemDoubleClicked.connect(lambda _: self._remove_selected_addition_signal())
#         add_layout.addWidget(self.list_addition_signals)

#         add_actions_row = QHBoxLayout()
#         self.btn_remove_addition_signal = QPushButton("Remove")
#         self.btn_remove_addition_signal.clicked.connect(self._remove_selected_addition_signal)
#         self.btn_clear_addition_signals = QPushButton("Clear")
#         self.btn_clear_addition_signals.clicked.connect(self._clear_addition_signals)
#         self.lbl_addition_count = QLabel("0 signals in sum")
#         self.lbl_addition_count.setStyleSheet("color: #64748b; font-size: 11px;")
#         add_actions_row.addWidget(self.btn_remove_addition_signal)
#         add_actions_row.addWidget(self.btn_clear_addition_signals)
#         add_actions_row.addStretch()
#         add_actions_row.addWidget(self.lbl_addition_count)
#         add_layout.addLayout(add_actions_row)

#         self.param_box_layout.addWidget(self.widget_addition_signals)

#         self.widget_quantization = QWidget()
#         quant_layout = QVBoxLayout(self.widget_quantization)
#         quant_layout.setContentsMargins(0, 0, 0, 0)
#         quant_layout.setSpacing(6)

#         mode_row = QHBoxLayout()
#         self.radio_quant_bits = QRadioButton("Number of Bits")
#         self.radio_quant_levels = QRadioButton("Number of Levels")
#         self.radio_quant_bits.setChecked(True)
#         mode_row.addWidget(self.radio_quant_bits)
#         mode_row.addWidget(self.radio_quant_levels)
#         quant_layout.addLayout(mode_row)

#         inputs_grid = QGridLayout()
#         inputs_grid.setContentsMargins(0, 0, 0, 0)
#         inputs_grid.setSpacing(6)

#         inputs_grid.addWidget(QLabel("Bits (B):"), 0, 0)
#         self.spin_quant_bits = QSpinBox()
#         self.spin_quant_bits.setRange(1, 16)
#         self.spin_quant_bits.setValue(3)
#         self.spin_quant_bits.setFixedWidth(90)
#         inputs_grid.addWidget(self.spin_quant_bits, 0, 1)

#         inputs_grid.addWidget(QLabel("Levels (L):"), 1, 0)
#         self.spin_quant_levels = QSpinBox()
#         self.spin_quant_levels.setRange(2, 65536)
#         self.spin_quant_levels.setValue(8)
#         self.spin_quant_levels.setFixedWidth(90)
#         self.spin_quant_levels.setEnabled(False)
#         inputs_grid.addWidget(self.spin_quant_levels, 1, 1)

#         quant_layout.addLayout(inputs_grid)

#         self.lbl_quant_derived = QLabel("Derived: 8 levels")
#         self.lbl_quant_derived.setStyleSheet("color: #2563eb; font-weight: 600; font-size: 11px;")
#         quant_layout.addWidget(self.lbl_quant_derived)

#         self.radio_quant_bits.toggled.connect(self._on_quant_mode_changed)
#         self.spin_quant_bits.valueChanged.connect(self._on_quant_bits_changed)
#         self.spin_quant_levels.valueChanged.connect(self._on_quant_levels_changed)

#         self.param_box_layout.addWidget(self.widget_quantization)

#         self.dynamic_params_container = QWidget()
#         self.dynamic_params_layout = QVBoxLayout(self.dynamic_params_container)
#         self.dynamic_params_layout.setContentsMargins(0, 0, 0, 0)
#         self.dynamic_params_layout.setSpacing(6)
#         self.param_box_layout.addWidget(self.dynamic_params_container)

#         layout.addWidget(self.param_box)

#         self.btn_apply = QPushButton("Apply Operation")
#         self.btn_apply.setObjectName("PrimaryButton")
#         self.btn_apply.clicked.connect(self._on_apply_operation_clicked)
#         layout.addWidget(self.btn_apply)

#         res_btn_layout = QHBoxLayout()
#         self.btn_save_result = QPushButton("Save Result (.txt)")
#         self.btn_save_result.clicked.connect(self._on_save_result_clicked)
#         self.btn_save_result.setEnabled(False)

#         self.btn_add_error_sig = QPushButton("+ Add Error Signal")
#         self.btn_add_error_sig.clicked.connect(self._on_add_error_sig_clicked)
#         self.btn_add_error_sig.setEnabled(False)

#         self.btn_clear_result = QPushButton("Clear Result")
#         self.btn_clear_result.setObjectName("DangerButton")
#         self.btn_clear_result.clicked.connect(self._on_clear_result_clicked)
#         self.btn_clear_result.setEnabled(False)

#         res_btn_layout.addWidget(self.btn_save_result)
#         res_btn_layout.addWidget(self.btn_add_error_sig)
#         res_btn_layout.addWidget(self.btn_clear_result)
#         layout.addLayout(res_btn_layout)

#         self.lbl_status_badge = QLabel("Ready.")
#         self.lbl_status_badge.setObjectName("StatusBadge")
#         layout.addWidget(self.lbl_status_badge)

#         scroll.setWidget(content)
#         card_layout.addWidget(scroll)

#         self._on_operation_changed(self.combo_op.currentIndex())
#         return card

#     def _create_test_tab(self) -> QWidget:
#         container = QWidget()
#         layout = QHBoxLayout(container)
#         layout.setContentsMargins(8, 8, 8, 8)
#         layout.setSpacing(10)

#         left_card = QFrame()
#         left_card.setProperty("class", "CardWidget")
#         left_layout = QVBoxLayout(left_card)
#         left_layout.setContentsMargins(14, 12, 14, 12)
#         left_layout.setSpacing(10)

#         suite_row = QHBoxLayout()
#         lbl_test_title = QLabel("Lab Verification")
#         lbl_test_title.setProperty("class", "CardHeader")
#         suite_row.addWidget(lbl_test_title)
#         suite_row.addStretch()

#         self.combo_test_suite = QComboBox()
#         self.combo_test_suite.addItems(["All Labs (Labs 1,3 & 5)", "Lab 1", "Lab 3", "Lab 5"])
#         suite_row.addWidget(self.combo_test_suite)
#         left_layout.addLayout(suite_row)

#         btn_run_all = QPushButton("Run Tests")
#         btn_run_all.setObjectName("PrimaryButton")
#         btn_run_all.clicked.connect(self._run_all_tests)
#         left_layout.addWidget(btn_run_all)

#         self.table_test_results = QTableWidget()
#         self.table_test_results.setColumnCount(3)
#         self.table_test_results.setHorizontalHeaderLabels(["Test Case", "Status", "Message"])
#         self.table_test_results.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
#         self.table_test_results.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeMode.ResizeToContents)
#         self.table_test_results.horizontalHeader().setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
#         self.table_test_results.verticalHeader().setVisible(False)
#         self.table_test_results.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
#         self.table_test_results.itemSelectionChanged.connect(self._on_test_row_selected)
#         left_layout.addWidget(self.table_test_results)

#         btn_load_to_main = QPushButton("Load Selected Result into Main")
#         btn_load_to_main.clicked.connect(self._load_test_to_main)
#         left_layout.addWidget(btn_load_to_main)

#         layout.addWidget(left_card, stretch=5)

#         right_card = QFrame()
#         right_card.setProperty("class", "CardWidget")
#         right_layout = QVBoxLayout(right_card)
#         right_layout.setContentsMargins(14, 12, 14, 12)
#         right_layout.setSpacing(10)

#         lbl_viz_title = QLabel("Test Signal Visualization")
#         lbl_viz_title.setProperty("class", "CardHeader")
#         right_layout.addWidget(lbl_viz_title)

#         self.test_canvas = SignalCanvas(self)
#         right_layout.addWidget(self.test_canvas, stretch=6)

#         lbl_log = QLabel("Test Output Log")
#         lbl_log.setStyleSheet("font-weight: 600; font-size: 12px; color: #334155;")
#         right_layout.addWidget(lbl_log)

#         self.txt_test_log = QTextEdit()
#         self.txt_test_log.setReadOnly(True)
#         self.txt_test_log.setStyleSheet("background-color: #f8fafc; font-size: 12px; border: 1px solid #e2e8f0; border-radius: 4px;")
#         right_layout.addWidget(self.txt_test_log, stretch=4)

#         layout.addWidget(right_card, stretch=5)
#         return container

#     def _run_all_tests(self):
#         sel = self.combo_test_suite.currentText()
#         if "Lab 1" in sel and "All" not in sel:
#             suite = "lab1"
#         elif "Lab 3" in sel and "All" not in sel:
#             suite = "lab3"
#         elif "Lab 5" in sel and "All" not in sel:
#             suite = "lab5"
#         else:
#             suite = "all"

#         self.last_test_results = run_all_lab_tests(suite)
#         self.table_test_results.setRowCount(len(self.last_test_results))

#         log_lines = []
#         for row, res in enumerate(self.last_test_results):
#             item_name = QTableWidgetItem(res["name"])
#             self.table_test_results.setItem(row, 0, item_name)

#             status_text = "PASSED" if res["passed"] else "FAILED"
#             item_status = QTableWidgetItem(status_text)
#             item_status.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
#             item_status.setForeground(QColor("#16a34a" if res["passed"] else "#dc2626"))
#             font = item_status.font()
#             font.setBold(True)
#             item_status.setFont(font)
#             self.table_test_results.setItem(row, 1, item_status)

#             item_msg = QTableWidgetItem(res["message"])
#             self.table_test_results.setItem(row, 2, item_msg)

#             log_lines.append(f"[{status_text}] {res['name']}: {res['message']}")

#         self.txt_test_log.setPlainText("\n".join(log_lines))

#         if self.last_test_results:
#             self.table_test_results.selectRow(0)
#             self._on_test_row_selected()

#     def _on_test_row_selected(self):
#         selected = self.table_test_results.selectedItems()
#         if not selected or not hasattr(self, 'last_test_results'):
#             return
#         row = self.table_test_results.currentRow()
#         if 0 <= row < len(self.last_test_results):
#             data = self.last_test_results[row]
#             res_sig = data.get("result_signal")
#             s1 = data.get("s1")
#             s2 = data.get("s2")

#             vis = []
#             if s1:
#                 vis.append(s1)
#             if s2 and ("Signal2" in data["name"] or data["name"].startswith(("Correlation -", "FIR -"))):
#                 vis.append(s2)

#             self.test_canvas.plot_signals(vis, res_sig, show_result=(res_sig is not None))

#     def _load_test_to_main(self):
#         selected = self.table_test_results.selectedItems()
#         if not selected or not hasattr(self, 'last_test_results'):
#             return
#         row = self.table_test_results.currentRow()
#         if 0 <= row < len(self.last_test_results):
#             data = self.last_test_results[row]
#             res_sig = data.get("result_signal")
#             s1 = data.get("s1")
#             s2 = data.get("s2")

#             self.signals = []
#             if s1:
#                 self.signals.append(s1.copy())
#             if s2 and ("Signal2" in data["name"] or data["name"].startswith(("Correlation -", "FIR -"))):
#                 self.signals.append(s2.copy())

#             if res_sig and hasattr(res_sig, "quantization_data"):
#                 alias_base = s1.alias if s1 else "X"
#                 q_sig = res_sig.copy(
#                     new_name=f"{alias_base}_Quantized",
#                     new_alias=f"{alias_base}_Q"
#                 )
#                 self.signals.append(q_sig)
#                 self.result_signal = None
#                 self.active_signal_name = q_sig.name
#             else:
#                 self.result_signal = res_sig.copy(new_name="Result") if res_sig else None
#                 if self.signals:
#                     self.active_signal_name = self.signals[0].name

#             self.current_operation_name = data["name"]
#             self.procedural_steps = [data["message"]]
#             self._rebuild_signals_ui()
#             self._update_views()
#             self.tabs.setCurrentIndex(0)

#     def _on_add_signal_to_addition_list(self):
#         sig = self.combo_add_signal.currentData()
#         if not sig:
#             return
#         item = QListWidgetItem(f"{sig.name} ({sig.alias}) - {sig.n_samples} samples")
#         item.setData(Qt.ItemDataRole.UserRole, sig)
#         self.list_addition_signals.addItem(item)
#         self._update_addition_count_label()

#     def _add_all_to_addition_list(self):
#         for sig in self.signals:
#             item = QListWidgetItem(f"{sig.name} ({sig.alias}) - {sig.n_samples} samples")
#             item.setData(Qt.ItemDataRole.UserRole, sig)
#             self.list_addition_signals.addItem(item)
#         self._update_addition_count_label()

#     def _remove_selected_addition_signal(self):
#         row = self.list_addition_signals.currentRow()
#         if row >= 0:
#             self.list_addition_signals.takeItem(row)
#             self._update_addition_count_label()

#     def _clear_addition_signals(self):
#         self.list_addition_signals.clear()
#         self._update_addition_count_label()

#     def _update_addition_count_label(self):
#         count = self.list_addition_signals.count()
#         self.lbl_addition_count.setText(f"{count} signal{'s' if count != 1 else ''} in sum")

#     def _on_operation_changed(self, index: int):
#         data = self.combo_op.currentData()
#         if not data:
#             return

#         while self.dynamic_params_layout.count():
#             item = self.dynamic_params_layout.takeAt(0)
#             if item.widget():
#                 item.widget().deleteLater()
#         self.param_inputs = {}

#         algo: DSPAlgorithm = data

#         if algo.category in ("conversion", "quantization"):
#             self.widget_quantization.setVisible(True)
#             self.widget_addition_signals.setVisible(False)
#             self.widget_two_signals.setVisible(False)
#             self._on_quant_mode_changed()
#         elif algo.category == "multi_signals":
#             self.widget_quantization.setVisible(False)
#             self.widget_addition_signals.setVisible(True)
#             self.widget_two_signals.setVisible(False)
#         elif algo.category == "two_signals":
#             self.widget_quantization.setVisible(False)
#             self.widget_addition_signals.setVisible(False)
#             self.widget_two_signals.setVisible(True)
#         else:
#             self.widget_quantization.setVisible(False)
#             self.widget_addition_signals.setVisible(False)
#             self.widget_two_signals.setVisible(False)

#         if algo.params:
#             self.dynamic_params_container.setVisible(True)
#             for param in algo.params:
#                 row = QWidget()
#                 row_l = QHBoxLayout(row)
#                 row_l.setContentsMargins(0, 0, 0, 0)

#                 lbl = QLabel(param.label)
#                 row_l.addWidget(lbl)
#                 row_l.addStretch()

#                 if param.param_type == "float":
#                     lo = param.min_value if param.min_value is not None else -10000.0
#                     hi = param.max_value if param.max_value is not None else 10000.0
#                     spin = QDoubleSpinBox()
#                     spin.setRange(lo, hi)
#                     spin.setValue(float(param.default_value))
#                     spin.setSingleStep(param.step if param.step is not None else 0.5)
#                     spin.setFixedWidth(100)
#                     row_l.addWidget(spin)
#                     self.param_inputs[param.name] = spin

#                 elif param.param_type == "int":
#                     lo = int(param.min_value) if param.min_value is not None else -1000
#                     hi = int(param.max_value) if param.max_value is not None else 1000
#                     spin_int = QSpinBox()
#                     spin_int.setRange(lo, hi)
#                     spin_int.setValue(int(param.default_value))
#                     spin_int.setSingleStep(int(param.step) if param.step is not None else 1)
#                     spin_int.setFixedWidth(100)
#                     row_l.addWidget(spin_int)
#                     self.param_inputs[param.name] = spin_int
#                 elif param.param_type == "choice":
#                     combo = QComboBox()
#                     combo.addItems(param.options)
#                     if param.default_value in param.options:
#                         combo.setCurrentText(str(param.default_value))
#                     row_l.addWidget(combo)
#                     self.param_inputs[param.name] = combo

#                 elif param.param_type == "bool":
#                     chk = QCheckBox()
#                     chk.setChecked(bool(param.default_value))
#                     row_l.addWidget(chk)
#                     self.param_inputs[param.name] = chk

#                 self.dynamic_params_layout.addWidget(row)
#         else:
#             self.dynamic_params_container.setVisible(False)

#     def _get_dynamic_param_values(self) -> Dict[str, Any]:
#         vals = {}
#         for name, widget in self.param_inputs.items():
#             if isinstance(widget, (QDoubleSpinBox, QSpinBox)):
#                 vals[name] = widget.value()
#             elif isinstance(widget, QComboBox):
#                 vals[name] = widget.currentText()
#             elif isinstance(widget, QCheckBox):
#                 vals[name] = widget.isChecked()
#         return vals

#     def _on_quant_mode_changed(self):
#         use_bits = self.radio_quant_bits.isChecked()
#         self.spin_quant_bits.setEnabled(use_bits)
#         self.spin_quant_levels.setEnabled(not use_bits)
#         if use_bits:
#             self._on_quant_bits_changed(self.spin_quant_bits.value())
#         else:
#             self._on_quant_levels_changed(self.spin_quant_levels.value())

#     def _on_quant_bits_changed(self, val):
#         if self.radio_quant_bits.isChecked():
#             levels = 2 ** val
#             self.lbl_quant_derived.setText(f"Derived: {levels} levels")

#     def _on_quant_levels_changed(self, val):
#         if self.radio_quant_levels.isChecked():
#             bits = math.ceil(math.log2(val)) if val > 0 else 1
#             self.lbl_quant_derived.setText(f"Derived: {bits} bits")

#     def _on_add_error_sig_clicked(self):
#         active_sig = self._get_active_signal()
#         target = None
#         if active_sig and hasattr(active_sig, "error_signal") and active_sig.error_signal:
#             target = active_sig
#         elif self.result_signal and hasattr(self.result_signal, "error_signal") and self.result_signal.error_signal:
#             target = self.result_signal
#         if target:
#             err_sig = target.error_signal.copy()
#             self.signals.append(err_sig)
#             self.lbl_status_badge.setText(f"Added error signal '{err_sig.name}' to signals.")
#             self._rebuild_signals_ui()
#             self._update_views()

#     def _rebuild_signals_ui(self):
#         prev_states = {}
#         for name, data in self.signal_widgets.items():
#             if "chk" in data:
#                 prev_states[name] = data["chk"].isChecked()

#         while self.signals_container_layout.count():
#             item = self.signals_container_layout.takeAt(0)
#             if item.widget():
#                 item.widget().deleteLater()

#         self.signal_widgets = {}
#         letters = ['X', 'Y', 'Z', 'W', 'A', 'B', 'C', 'D', 'E']

#         for i, sig in enumerate(self.signals):
#             if not sig.alias or sig.alias.startswith('S') or len(sig.alias) > 3:
#                 sig.alias = letters[i] if i < len(letters) else f"S{i+1}"

#             row = self._create_signal_row(
#                 name=sig.name,
#                 alias=sig.alias,
#                 color=PALETTE[i % len(PALETTE)],
#                 is_result=False,
#                 was_checked=prev_states.get(sig.name, True)
#             )
#             self.signals_container_layout.addWidget(row)

#         if self.result_signal is not None:
#             res_row = self._create_signal_row(
#                 name=self.result_signal.name,
#                 alias="R",
#                 color=COLOR_RESULT,
#                 is_result=True,
#                 was_checked=self.show_result
#             )
#             self.signals_container_layout.addWidget(res_row)

#         self.combo_sig_a.clear()
#         self.combo_sig_b.clear()
#         self.combo_add_signal.clear()
#         for sig in self.signals:
#             self.combo_sig_a.addItem(f"{sig.name} ({sig.alias})", sig)
#             self.combo_sig_b.addItem(f"{sig.name} ({sig.alias})", sig)
#             self.combo_add_signal.addItem(f"{sig.name} ({sig.alias})", sig)
#         if len(self.signals) >= 2:
#             self.combo_sig_b.setCurrentIndex(1)

#         for i in range(self.list_addition_signals.count() - 1, -1, -1):
#             item = self.list_addition_signals.item(i)
#             sig = item.data(Qt.ItemDataRole.UserRole)
#             if sig not in self.signals:
#                 self.list_addition_signals.takeItem(i)

#         if self.list_addition_signals.count() == 0 and len(self.signals) >= 2:
#             self._add_all_to_addition_list()
#         else:
#             self._update_addition_count_label()

#         if not self.active_signal_name or not self._get_signal_by_name(self.active_signal_name):
#             if self.signals:
#                 self._set_active_signal(self.signals[0].name)
#             elif self.result_signal:
#                 self._set_active_signal(self.result_signal.name)
#             else:
#                 self.active_signal_name = None
#                 self.lbl_active_signal.setText("Target Signal: None")
#         else:
#             self._set_active_signal(self.active_signal_name)

#     def _create_signal_row(self, name: str, alias: str, color: str, is_result: bool, was_checked: bool) -> QFrame:
#         frame = QFrame()
#         frame.setStyleSheet("QFrame { background-color: #ffffff; border: 1px solid #e2e8f0; border-radius: 5px; }")
#         row_l = QHBoxLayout(frame)
#         row_l.setContentsMargins(6, 3, 6, 3)
#         row_l.setSpacing(6)

#         chk = QCheckBox()
#         chk.setChecked(was_checked)
#         if is_result:
#             chk.toggled.connect(self._on_result_visibility_toggled)
#         else:
#             chk.toggled.connect(lambda _: self._update_views())
#         row_l.addWidget(chk)

#         swatch = QFrame()
#         swatch.setFixedSize(10, 10)
#         swatch.setStyleSheet(f"background-color: {color}; border-radius: 5px; border: none;")
#         row_l.addWidget(swatch)

#         btn = QPushButton(f"{name} ({alias})")
#         btn.setStyleSheet(f"QPushButton {{ text-align: left; border: none; background: transparent; color: {color}; font-weight: 600; padding: 2px 4px; }} QPushButton:hover {{ background-color: #f1f5f9; }}")
#         btn.clicked.connect(lambda _, n=name: self._set_active_signal(n))
#         row_l.addWidget(btn, stretch=1)

#         self.signal_widgets[name] = {"frame": frame, "chk": chk, "btn": btn, "is_result": is_result}
#         return frame

#     def _set_active_signal(self, name: str):
#         self.active_signal_name = name

#         for sig_name, data in self.signal_widgets.items():
#             frame = data["frame"]
#             if sig_name == name:
#                 frame.setStyleSheet("QFrame { background-color: #eff6ff; border: 1.5px solid #2563eb; border-radius: 5px; }")
#             else:
#                 frame.setStyleSheet("QFrame { background-color: #ffffff; border: 1px solid #e2e8f0; border-radius: 5px; }")

#         sig = self._get_signal_by_name(name)
#         if sig:
#             self.lbl_active_signal.setText(f"Target Signal: {sig.name} ({sig.alias})")
#             for i in range(self.combo_sig_a.count()):
#                 if self.combo_sig_a.itemData(i) == sig:
#                     self.combo_sig_a.setCurrentIndex(i)
#                     break
#         else:
#             self.lbl_active_signal.setText(f"Target Signal: {name}")

#         self._update_details_table()

#     def _get_signal_by_name(self, name: str) -> Optional[Signal]:
#         for s in self.signals:
#             if s.name == name or s.alias == name:
#                 return s
#         if self.result_signal and (self.result_signal.name == name or name == "Result"):
#             return self.result_signal
#         return None

#     def _get_active_signal(self) -> Optional[Signal]:
#         if self.active_signal_name:
#             sig = self._get_signal_by_name(self.active_signal_name)
#             if sig:
#                 return sig
#         visible = self._get_visible_signals()
#         if visible:
#             return visible[0]
#         if self.signals:
#             return self.signals[0]
#         return self.result_signal

#     def _on_result_visibility_toggled(self, checked: bool):
#         self.show_result = checked
#         self._update_views()

#     def _get_visible_signals(self) -> List[Signal]:
#         visible = []
#         for sig in self.signals:
#             if sig.name in self.signal_widgets:
#                 if self.signal_widgets[sig.name]["chk"].isChecked():
#                     visible.append(sig)
#             else:
#                 visible.append(sig)
#         return visible

#     def _update_views(self):
#         visible_signals = self._get_visible_signals()
#         effective_result = self.result_signal if (self.result_signal is not None and self.show_result) else None

#         self.canvas.plot_signals(visible_signals, effective_result, show_result=self.show_result)
#         self._update_details_table()

#         has_result = (self.result_signal is not None)
#         self.btn_save_result.setEnabled(has_result)
#         self.btn_clear_result.setEnabled(has_result)
#         if hasattr(self, 'btn_add_error_sig'):
#             active_sig = self._get_active_signal()
#             has_error = (
#                 (active_sig and hasattr(active_sig, "error_signal") and active_sig.error_signal is not None)
#                 or (self.result_signal and hasattr(self.result_signal, "error_signal") and self.result_signal.error_signal is not None)
#             )
#             self.btn_add_error_sig.setEnabled(bool(has_error))

#     def _update_details_table(self):
#         target_sig = self._get_active_signal()
#         if target_sig is None or target_sig.n_samples == 0:
#             if hasattr(self, 'lbl_details_title'):
#                 self.lbl_details_title.setText("Signal Details")
#             self.table_details.setRowCount(0)
#             self.table_details.setColumnCount(0)
#             return

#         if hasattr(self, 'lbl_details_title'):
#             self.lbl_details_title.setText(f"Signal Details: {target_sig.name} ({target_sig.alias})")

#         qdata = getattr(target_sig, "quantization_data", None)
#         if qdata:
#             headers = ["Index (n)", "x(n)", "Interval", "Encoded", "Quantized x̂(n)", "Error e(n)"]
#             self.table_details.setColumnCount(6)
#             self.table_details.setHorizontalHeaderLabels(headers)
#             self.table_details.setRowCount(target_sig.n_samples)

#             orig_samples = qdata.get("original_samples", target_sig.samples)
#             intervals = qdata.get("interval_indices", [])
#             encoded = qdata.get("encoded_values", [])
#             quantized = qdata.get("quantized_values", target_sig.samples)
#             errors = qdata.get("error_values", [])

#             for row, n in enumerate(target_sig.indices):
#                 item_idx = QTableWidgetItem(str(int(n)))
#                 item_idx.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
#                 self.table_details.setItem(row, 0, item_idx)

#                 x_val = orig_samples[row] if row < len(orig_samples) else 0.0
#                 item_orig = QTableWidgetItem(f"{x_val:.3f}")
#                 item_orig.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
#                 self.table_details.setItem(row, 1, item_orig)

#                 iv_val = intervals[row] if row < len(intervals) else ""
#                 item_iv = QTableWidgetItem(str(iv_val))
#                 item_iv.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
#                 self.table_details.setItem(row, 2, item_iv)

#                 code_val = encoded[row] if row < len(encoded) else ""
#                 item_code = QTableWidgetItem(str(code_val))
#                 item_code.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
#                 font = item_code.font()
#                 font.setFamily("Consolas, Courier New, monospace")
#                 item_code.setFont(font)
#                 self.table_details.setItem(row, 3, item_code)

#                 q_val = quantized[row] if row < len(quantized) else 0.0
#                 item_q = QTableWidgetItem(f"{q_val:.3f}")
#                 item_q.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
#                 item_q.setForeground(QColor("#16a34a"))
#                 self.table_details.setItem(row, 4, item_q)

#                 e_val = errors[row] if row < len(errors) else 0.0
#                 item_err = QTableWidgetItem(f"{e_val:.3f}")
#                 item_err.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
#                 item_err.setForeground(QColor("#d97706"))
#                 self.table_details.setItem(row, 5, item_err)
#         else:
#             headers = ["Index (n)", f"Value ({target_sig.alias})"]
#             self.table_details.setColumnCount(2)
#             self.table_details.setHorizontalHeaderLabels(headers)
#             self.table_details.setRowCount(target_sig.n_samples)

#             is_result = (self.result_signal is not None and target_sig == self.result_signal)
#             for row, (n, val) in enumerate(zip(target_sig.indices, target_sig.samples)):
#                 item_idx = QTableWidgetItem(str(int(n)))
#                 item_idx.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
#                 self.table_details.setItem(row, 0, item_idx)

#                 item_val = QTableWidgetItem(f"{val:.2f}")
#                 item_val.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
#                 if is_result:
#                     item_val.setForeground(QColor("#16a34a"))
#                 self.table_details.setItem(row, 1, item_val)

#     def _on_apply_operation_clicked(self):
#         algo: DSPAlgorithm = self.combo_op.currentData()
#         if not algo:
#             return

#         self.procedural_steps = []

#         try:
#             params = self._get_dynamic_param_values()
#             sources: List[Signal] = []

#             if algo.category in ("conversion", "quantization"):
#                 target_sig = self._get_active_signal()
#                 if not target_sig:
#                     QMessageBox.warning(self, "No Target Signal", "Please click a signal to select it.")
#                     return
#                 mode = "bits" if self.radio_quant_bits.isChecked() else "levels"
#                 num_bits = self.spin_quant_bits.value()
#                 num_levels = self.spin_quant_levels.value()

#                 alias_prefix = target_sig.alias or "X"
#                 base_name = f"{alias_prefix}_Quantized"
#                 existing = {s.name for s in self.signals}
#                 sig_name = base_name
#                 c = 2
#                 while sig_name in existing:
#                     sig_name = f"{base_name} ({c})"
#                     c += 1

#                 quantized_sig = algo.run_func(
#                     target_sig,
#                     mode=mode,
#                     num_bits=num_bits,
#                     num_levels=num_levels,
#                     new_name=sig_name,
#                     new_alias=f"{alias_prefix}_Q"
#                 )
#                 if target_sig.fs:
#                     quantized_sig.fs = target_sig.fs

#                 self.signals.append(quantized_sig)
#                 self.active_signal_name = quantized_sig.name
#                 self.current_operation_name = f"Quantization on {target_sig.name}"
#                 qdata = quantized_sig.quantization_data
#                 self.lbl_status_badge.setText(
#                     f"Created '{quantized_sig.name}': L={qdata['num_levels']}, B={qdata['num_bits']} bits."
#                 )
#                 self._rebuild_signals_ui()
#                 self._update_views()
#                 return

#             elif algo.category == "single_signal":
#                 target_sig = self._get_active_signal()
#                 if not target_sig:
#                     QMessageBox.warning(self, "No Target Signal", "Please click a signal to select it.")
#                     return
#                 self.result_signal = algo.run_func(target_sig, **params)
#                 sources = [target_sig]
#                 self.current_operation_name = f"{algo.name} on {target_sig.name}"
#                 self.lbl_status_badge.setText(f"{algo.name} executed successfully.")

#             elif algo.category == "multi_signals":
#                 addition_signals = []
#                 for i in range(self.list_addition_signals.count()):
#                     item = self.list_addition_signals.item(i)
#                     sig = item.data(Qt.ItemDataRole.UserRole)
#                     if sig:
#                         addition_signals.append(sig)

#                 if not addition_signals:
#                     QMessageBox.warning(self, "No Signals in List", "Please add at least one signal to the addition list.")
#                     return
#                 self.result_signal = algo.run_func(addition_signals, **params)
#                 sources = addition_signals
#                 self.current_operation_name = f"{algo.name} on {len(addition_signals)} signals"
#                 self.lbl_status_badge.setText(f"{algo.name} executed successfully.")

#             elif algo.category == "two_signals":
#                 sig_a = self.combo_sig_a.currentData()
#                 sig_b = self.combo_sig_b.currentData()
#                 if not sig_a or not sig_b:
#                     QMessageBox.warning(self, "Missing Signals", "Two signals are required.")
#                     return
#                 self.result_signal = algo.run_func(sig_a, sig_b, **params)
#                 sources = [sig_a, sig_b]
#                 self.current_operation_name = f"{algo.name}: {sig_a.name} and {sig_b.name}"
#                 self.lbl_status_badge.setText(f"{algo.name} executed successfully.")

#             # Keep the time axis: the result inherits fs only when every source
#             # signal has the same sampling frequency.
#             if (self.result_signal is not None and sources
#                     and all(s.fs for s in sources)
#                     and len({s.fs for s in sources}) == 1):
#                 self.result_signal.fs = sources[0].fs

#             self.show_result = True
#             self._rebuild_signals_ui()
#             self._update_views()

#         except Exception as e:
#             QMessageBox.critical(self, "Operation Error", str(e))
#             self.lbl_status_badge.setText(f"Error: {e}")

#     def _on_load_signal_clicked(self):
#         file_path, _ = QFileDialog.getOpenFileName(
#             self, "Open Signal File", "", "Text Files (*.txt);;All Files (*)"
#         )
#         if not file_path:
#             return

#         try:
#             letters = ['X', 'Y', 'Z', 'W', 'A', 'B', 'C', 'D']
#             next_idx = len(self.signals)
#             default_alias = letters[next_idx] if next_idx < len(letters) else f"S{next_idx + 1}"
#             base_name = os.path.splitext(os.path.basename(file_path))[0]
#             existing = {s.name for s in self.signals}
#             sig_name, counter = base_name, 2
#             while sig_name in existing:
#                 sig_name = f"{base_name} ({counter})"
#                 counter += 1

#             sig = read_signal_from_file(file_path, default_name=sig_name, default_alias=default_alias)
#             self.signals.append(sig)
#             self.active_signal_name = sig.name

#             self._rebuild_signals_ui()
#             self._update_views()
#             self.lbl_status_badge.setText(f"Loaded '{sig.name}' ({sig.n_samples} samples).")

#         except Exception as e:
#             QMessageBox.critical(self, "File Load Error", f"Could not load signal file:\n{str(e)}")

#     def _on_generate_signal(self, kind):
#         dlg = GenerateSignalDialog(kind, self)
#         if dlg.exec() != QDialog.DialogCode.Accepted:
#             return
#         k, A, theta, f, fs, dur = dlg.values()
#         try:
#             letters = ['X', 'Y', 'Z', 'W', 'A', 'B', 'C', 'D']
#             idx = len(self.signals)
#             alias = letters[idx] if idx < len(letters) else f"S{idx + 1}"
#             base = "Sine" if k == "sin" else "Cosine"
#             existing = {s.name for s in self.signals}
#             name, c = base, 2
#             while name in existing:
#                 name = f"{base} {c}"
#                 c += 1

#             sig = generate_signal(k, A, theta, f, fs, dur, name=name, alias=alias)
#             self.signals.append(sig)
#             self.active_signal_name = sig.name
#             self._rebuild_signals_ui()
#             self._update_views()
#             self.lbl_status_badge.setText(f"Generated '{sig.name}' ({sig.n_samples} samples).")
#         except Exception as e:
#             QMessageBox.critical(self, "Generation Error", str(e))

#     def _on_remove_signal_clicked(self):
#         if not self.signals:
#             return

#         target_sig = self._get_active_signal()
#         if not target_sig:
#             target_sig = self.signals[-1]

#         if target_sig in self.signals:
#             self.signals.remove(target_sig)
#             self.lbl_status_badge.setText(f"Removed signal '{target_sig.name}'.")
#             self.active_signal_name = self.signals[0].name if self.signals else None
#             self._rebuild_signals_ui()
#             self._update_views()

#     def _on_save_result_clicked(self):
#         if self.result_signal is None:
#             QMessageBox.warning(self, "No Result", "No result signal to save.")
#             return

#         file_path, _ = QFileDialog.getSaveFileName(
#             self, "Save Result Signal", "result_signal.txt", "Text Files (*.txt);;All Files (*)"
#         )
#         if not file_path:
#             return

#         try:
#             write_signal_to_file(self.result_signal, file_path)
#             self.lbl_status_badge.setText(f"Result saved to {os.path.basename(file_path)}.")
#             QMessageBox.information(self, "Saved", f"Result signal saved successfully to:\n{file_path}")
#         except Exception as e:
#             QMessageBox.critical(self, "Save Error", f"Could not save file:\n{str(e)}")

#     def _on_clear_result_clicked(self):
#         if self.result_signal is not None and self.active_signal_name == self.result_signal.name:
#             self.active_signal_name = self.signals[0].name if self.signals else None
#         self.result_signal = None
#         self.current_operation_name = "None"
#         self.procedural_steps = []
#         self._rebuild_signals_ui()
#         self._update_views()
#         self.lbl_status_badge.setText("Result cleared.")

#     def _load_initial_signals(self):
#         base_dir = os.path.dirname(os.path.abspath(__file__))
#         task_dir = os.path.join(base_dir, "tasks", "Lab 1", "Task 1 testcases and testing functions")
#         s1 = find_file_ci(task_dir, "Signal1.txt")
#         s2 = find_file_ci(task_dir, "Signal2.txt")
#         if s1 and s2:
#             self.signals = [
#                 read_signal_from_file(s1, default_name="Signal 1", default_alias="X"),
#                 read_signal_from_file(s2, default_name="Signal 2", default_alias="Y")
#             ]
#         self.result_signal = None
#         self._rebuild_signals_ui()
#         self._update_views()

#     def _toggle_stems(self):
#         self.canvas.show_stems = self.btn_stems.isChecked()
#         self.btn_stems.setText("Stems: ON" if self.canvas.show_stems else "Stems: OFF")
#         self._update_views()

#     def _toggle_lines(self):
#         self.canvas.show_lines = self.btn_lines.isChecked()
#         self.btn_lines.setText("Lines: ON" if self.canvas.show_lines else "Lines: OFF")
#         self._update_views()

#     def _toggle_grid(self):
#         self.canvas.show_grid = self.btn_grid.isChecked()
#         self.btn_grid.setText("Grid: ON" if self.canvas.show_grid else "Grid: OFF")
#         self._update_views()


# def run_app():
#     app = QApplication.instance() or QApplication(sys.argv)
#     app.setStyleSheet(QSS_STYLE)
#     win = DSPMainWindow()
#     win.show()
#     return app.exec()
import os
import sys
import math
from typing import Dict, List, Optional, Any

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QGridLayout, QLabel, QPushButton, QComboBox, QSpinBox, QDoubleSpinBox,
    QCheckBox, QTableWidget, QTableWidgetItem, QHeaderView, QFileDialog,
    QMessageBox, QFrame, QTextEdit, QSplitter, QScrollArea, QTabWidget,
    QListWidget, QListWidgetItem, QDialog, QFormLayout, QDialogButtonBox,
    QMenu, QRadioButton
)

import matplotlib
matplotlib.use('QtAgg')
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from matplotlib.ticker import MaxNLocator
from reader import find_file_ci

from signal_model import Signal, read_signal_from_file, write_signal_to_file
from algorithm import (
    get_registered_algorithms, DSPAlgorithm, AlgorithmParam,
    generate_signal, continuous_curve
)
from algorithm.convolution import ALGORITHM as CONVOLUTION_ALGO
from algorithm.correlation import read_template
from algorithm.sharpening import FIRST_DERIVATIVE_ALGO, SECOND_DERIVATIVE_ALGO
from algorithm.moving_average import ALGORITHM as MOVING_AVG_ALGO
from algorithm.fourier import (
    FourierSpectrum, compute_dft, compute_idft, read_amplitude_phase_file
)
from test_runner import run_all_lab_tests, run_lab1_tests, run_lab3_tests


def collect_algorithms() -> List[DSPAlgorithm]:
    """Registered algorithms plus Convolution / Sharpening / Moving Average
    (added only if they are not already registered)."""
    algos = list(get_registered_algorithms())
    existing = {a.name for a in algos}
    for extra in (CONVOLUTION_ALGO, FIRST_DERIVATIVE_ALGO,
                  SECOND_DERIVATIVE_ALGO, MOVING_AVG_ALGO):
        if extra.name not in existing:
            algos.append(extra)
            existing.add(extra.name)
    return algos


COLOR_SIG1 = "#2563eb"
COLOR_SIG2 = "#ea580c"
COLOR_SIG3 = "#8b5cf6"
COLOR_SIG4 = "#0891b2"
COLOR_SIG5 = "#d97706"
COLOR_RESULT = "#16a34a"

PALETTE = [COLOR_SIG1, COLOR_SIG2, COLOR_SIG3, COLOR_SIG4, COLOR_SIG5]
MARKERS = ['o', 's', 'D', 'v', '^', 'p', '*']


QSS_STYLE = """
QMainWindow {
    background-color: #f8fafc;
}
QWidget {
    font-family: 'Segoe UI', Arial, sans-serif;
    color: #1e293b;
    font-size: 13px;
}
QFrame[class="CardWidget"] {
    background-color: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 8px;
}
QLabel[class="CardHeader"] {
    font-size: 14px;
    font-weight: 700;
    color: #0f172a;
}
QTabWidget::pane {
    border: none;
    background: transparent;
}
QTabBar::tab {
    background: #f1f5f9;
    color: #475569;
    font-weight: 600;
    font-size: 13px;
    padding: 7px 20px;
    border: 1px solid #cbd5e1;
    border-bottom: none;
    border-top-left-radius: 6px;
    border-top-right-radius: 6px;
    margin-right: 4px;
}
QTabBar::tab:selected {
    background: #ffffff;
    color: #2563eb;
    border-bottom: 2px solid #2563eb;
}
QTabBar::tab:hover {
    background: #e2e8f0;
}
QPushButton#GenerateSignalButton {
    background-color: #f1f5f9;
    color: #475569;
    border: 1px solid #cbd5e1;
    border-bottom: none;
    border-top-left-radius: 6px;
    border-top-right-radius: 6px;
    padding: 7px 20px;
    margin-left: 4px;
    font-size: 13px;
    font-weight: 600;
}
QPushButton#GenerateSignalButton:hover {
    background-color: #e2e8f0;
}
QTableWidget {
    background-color: #ffffff;
    border: 1px solid #e2e8f0;
    gridline-color: #f1f5f9;
    border-radius: 4px;
    font-size: 12px;
}
QTableWidget::item {
    padding: 4px;
}
QTableWidget::item:selected {
    background-color: #eff6ff;
    color: #1d4ed8;
}
QHeaderView::section {
    background-color: #f8fafc;
    color: #475569;
    font-weight: 600;
    border: none;
    border-bottom: 1px solid #e2e8f0;
    padding: 5px;
    font-size: 12px;
}
QListWidget {
    background-color: #ffffff;
    border: 1px solid #cbd5e1;
    border-radius: 5px;
    padding: 2px;
    font-size: 11px;
}
QListWidget::item {
    padding: 3px 5px;
    border-radius: 3px;
}
QListWidget::item:selected {
    background-color: #eff6ff;
    color: #1d4ed8;
}
QComboBox, QSpinBox, QDoubleSpinBox, QLineEdit {
    background-color: #ffffff;
    border: 1px solid #cbd5e1;
    border-radius: 5px;
    padding: 4px 8px;
    color: #0f172a;
    font-size: 12px;
}
QComboBox:focus, QSpinBox:focus, QDoubleSpinBox:focus, QLineEdit:focus {
    border: 1px solid #2563eb;
}
QPushButton {
    background-color: #ffffff;
    border: 1px solid #cbd5e1;
    border-radius: 5px;
    padding: 5px 12px;
    font-weight: 600;
    color: #334155;
    font-size: 12px;
}
QPushButton:hover {
    background-color: #f1f5f9;
}
QPushButton:disabled {
    background-color: #f8fafc;
    color: #94a3b8;
    border-color: #e2e8f0;
}
#PrimaryButton {
    background-color: #2563eb;
    color: #ffffff;
    border: 1px solid #1d4ed8;
    padding: 8px 16px;
    font-size: 13px;
    font-weight: 700;
    border-radius: 6px;
}
#PrimaryButton:hover {
    background-color: #1d4ed8;
}
#DangerButton {
    background-color: #fff1f2;
    color: #e11d48;
    border: 1px solid #fecdd3;
}
#DangerButton:hover {
    background-color: #ffe4e6;
}
#DangerButton:disabled {
    background-color: #f8fafc;
    color: #cbd5e1;
    border-color: #e2e8f0;
}
#StatusBadge {
    background-color: #f1f5f9;
    color: #334155;
    border: 1px solid #cbd5e1;
    border-radius: 4px;
    padding: 4px 8px;
    font-weight: 600;
    font-size: 12px;
}
#ActiveSignalBanner {
    background-color: #eff6ff;
    border: 1px solid #bfdbfe;
    border-radius: 5px;
    padding: 6px 10px;
    font-weight: 600;
    color: #1d4ed8;
    font-size: 12px;
}
#SignalsContainerBox, #ParamContainerBox {
    background-color: #f8fafc;
    border: 1px solid #cbd5e1;
    border-radius: 6px;
}
QSplitter::handle:vertical {
    background-color: #e2e8f0;
    height: 4px;
    border-radius: 2px;
}
QSplitter::handle:vertical:hover {
    background-color: #3b82f6;
}
QScrollBar:vertical {
    border: none;
    background: #f1f5f9;
    width: 6px;
    border-radius: 3px;
    margin: 0px;
}
QScrollBar::handle:vertical {
    background: #cbd5e1;
    min-height: 20px;
    border-radius: 3px;
}
QScrollBar::handle:vertical:hover {
    background: #94a3b8;
}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}
QScrollBar:horizontal {
    border: none;
    background: #f1f5f9;
    height: 6px;
    border-radius: 3px;
    margin: 0px;
}
QScrollBar::handle:horizontal {
    background: #cbd5e1;
    min-width: 20px;
    border-radius: 3px;
}
QScrollBar::handle:horizontal:hover {
    background: #94a3b8;
}
QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
    width: 0px;
}
"""


class SignalCanvas(FigureCanvas):
    def __init__(self, parent=None):
        self.fig = Figure(figsize=(8, 3.2), dpi=100, facecolor='#ffffff')
        self.ax = self.fig.add_subplot(111)
        super().__init__(self.fig)
        self.setParent(parent)
        self.show_stems = True
        self.show_lines = True
        self.show_grid = True
        self.continuous = False
        self.fig.tight_layout(pad=2.0)
        self.setMinimumHeight(200)

    @staticmethod
    def _x(sig):
        """Time axis (seconds) when the signal has a sampling frequency, else sample index."""
        return sig.indices / sig.fs if sig.fs else sig.indices

    def plot_signals(self, visible_signals: List[Signal], result_signal: Optional[Signal] = None, show_result: bool = True):
        self.ax.clear()
        self.ax.set_facecolor('#ffffff')

        if self.show_grid:
            self.ax.grid(True, linestyle='-', color='#f1f5f9', linewidth=1.0)
            self.ax.axhline(0, color='#cbd5e1', linewidth=1.0, linestyle='--')

        for idx, sig in enumerate(visible_signals):
            if sig.n_samples == 0:
                continue

            color = PALETTE[idx % len(PALETTE)]
            marker = MARKERS[idx % len(MARKERS)]
            label = f"{sig.name} ({sig.alias})"

            if self.show_stems:
                markerline, stemlines, _ = self.ax.stem(
                    self._x(sig), sig.samples,
                    linefmt=color, markerfmt=marker, basefmt=" "
                )
                markerline.set_markerfacecolor(color)
                markerline.set_markeredgecolor(color)
                markerline.set_markersize(5)
                stemlines.set_linewidth(1.0)
                stemlines.set_alpha(0.65)
                markerline.set_label(label if not self.show_lines else "_nolegend_")

            if self.show_lines:
                if self.continuous and sig.params:
                    t, y = continuous_curve(sig)
                    self.ax.plot(t, y, color=color, linewidth=1.5, label=label)
                else:
                    self.ax.plot(
                        self._x(sig), sig.samples,
                        color=color, marker=None if self.continuous else marker,
                        markersize=5, linewidth=1.2, label=label
                    )

        if show_result and result_signal is not None and result_signal.n_samples > 0:
            res_color = COLOR_RESULT
            res_marker = '^'
            res_label = f"{result_signal.name}"

            if self.show_stems:
                markerline, stemlines, _ = self.ax.stem(
                    self._x(result_signal), result_signal.samples,
                    linefmt=res_color, markerfmt=res_marker, basefmt=" "
                )
                markerline.set_markerfacecolor(res_color)
                markerline.set_markeredgecolor(res_color)
                markerline.set_markersize(6)
                stemlines.set_linewidth(1.2)
                stemlines.set_alpha(0.75)
                markerline.set_label(res_label if not self.show_lines else "_nolegend_")

            if self.show_lines:
                self.ax.plot(
                    self._x(result_signal), result_signal.samples,
                    color=res_color,
                    marker=None if self.continuous else res_marker,
                    markersize=6, linewidth=1.5, linestyle='-', label=res_label
                )

        timed = any(s.fs for s in visible_signals) or bool(
            show_result and result_signal is not None and result_signal.fs
        )
        self.ax.set_xlabel("Time (s)" if timed else "Sample Index",
                           fontsize=10, fontweight='bold', color='#334155')
        self.ax.set_ylabel("Amplitude", fontsize=10, fontweight='bold', color='#334155')
        self.ax.tick_params(colors='#475569', labelsize=9)
        if not timed:
            self.ax.xaxis.set_major_locator(MaxNLocator(integer=True))

        for spine in self.ax.spines.values():
            spine.set_color('#cbd5e1')
            spine.set_linewidth(0.8)

        handles, labels = self.ax.get_legend_handles_labels()
        if labels:
            self.ax.legend(loc='upper right', frameon=True, facecolor='#ffffff', edgecolor='#e2e8f0', fontsize=9)

        self.fig.tight_layout(pad=1.8)
        self.draw()


class FourierCanvas(FigureCanvas):
    def __init__(self, parent=None):
        self.fig = Figure(figsize=(8, 5), dpi=100, facecolor="#ffffff")
        self.amplitude_ax, self.phase_ax = self.fig.subplots(2, 1, sharex=True)
        super().__init__(self.fig)
        self.setParent(parent)
        self.setMinimumHeight(300)
        self.plot_spectrum(None)

    def plot_spectrum(self, spectrum: Optional[FourierSpectrum]):
        self.amplitude_ax.clear()
        self.phase_ax.clear()
        for ax in (self.amplitude_ax, self.phase_ax):
            ax.set_facecolor("#ffffff")
            ax.grid(True, color="#e2e8f0", linewidth=0.8)
            ax.tick_params(colors="#475569", labelsize=9)

        if spectrum is None:
            self.amplitude_ax.text(
                0.5, 0.5, "Compute or load a spectrum to display it.",
                ha="center", va="center", transform=self.amplitude_ax.transAxes,
                color="#64748b"
            )
        else:
            amp_marker, amp_stems, _ = self.amplitude_ax.stem(
                spectrum.frequencies, spectrum.amplitudes,
                basefmt=" ", markerfmt="o"
            )
            amp_marker.set_color("#2563eb")
            amp_stems.set_color("#2563eb")
            phase_marker, phase_stems, _ = self.phase_ax.stem(
                spectrum.frequencies, spectrum.phases,
                basefmt=" ", markerfmt="o"
            )
            phase_marker.set_color("#ea580c")
            phase_stems.set_color("#ea580c")
        self.amplitude_ax.set_ylabel("Amplitude", fontweight="bold")
        self.amplitude_ax.set_title(
            "Frequency-domain spectrum", color="#0f172a", fontweight="bold"
        )
        self.phase_ax.set_ylabel("Phase (rad)", fontweight="bold")
        self.phase_ax.set_xlabel("Frequency (Hz)", fontweight="bold")
        for ax in (self.amplitude_ax, self.phase_ax):
            for spine in ax.spines.values():
                spine.set_color("#cbd5e1")
        self.fig.tight_layout(pad=1.5)
        self.draw()



class GenerateSignalDialog(QDialog):
    def __init__(self, kind, parent=None):
        super().__init__(parent)

        self.kind = kind
        self.setWindowTitle(
            "Generate Sine Wave" if kind == "sin"
            else "Generate Cosine Wave"
        )

        self.setStyleSheet("""
            QDialog {
                background-color: #1e293b;
                color: white;
            }
            QLabel {
                color: white;
            }
            QDoubleSpinBox, QComboBox {
                background-color: #334155;
                color: white;
                border: 1px solid #64748b;
                border-radius: 5px;
                padding: 4px 8px;
            }
            QPushButton {
                background-color: #334155;
                color: white;
                border: 1px solid #64748b;
                border-radius: 5px;
                padding: 5px 12px;
            }
            QPushButton:hover {
                background-color: #475569;
            }
        """)

        def spin(lo, hi, val, step, decimals=3):
            s = QDoubleSpinBox()
            s.setRange(lo, hi)
            s.setDecimals(decimals)
            s.setSingleStep(step)
            s.setValue(val)
            return s

        self.amp = spin(-10000, 10000, 1.0, 0.5)
        self.theta = spin(-100, 100, 0.0, 0.1)
        self.freq = spin(0.001, 100000, 5.0, 1.0)
        self.fs = spin(0.001, 1000000, 100.0, 10.0)

        # Choose how the signal length is specified.
        self.duration_mode = QComboBox()
        self.duration_mode.addItems([
            "Duration (seconds)",
            "Number of periods"
        ])

        self.dur = spin(0.001, 1000, 1.0, 0.5)
        self.periods = spin(0.001, 100000, 4.0, 1.0)

        self.calculated_duration = QLabel()

        form = QFormLayout(self)
        form.addRow("Amplitude (A):", self.amp)
        form.addRow("Phase shift θ (radians):", self.theta)
        form.addRow("Analog frequency (Hz):", self.freq)
        form.addRow("Sampling frequency (Hz):", self.fs)
        form.addRow("Signal length input:", self.duration_mode)
        form.addRow("Duration (s):", self.dur)
        form.addRow("Number of periods:", self.periods)
        form.addRow("Calculated duration:", self.calculated_duration)

        self.duration_mode.currentIndexChanged.connect(
            self._update_length_mode
        )
        self.freq.valueChanged.connect(self._update_calculated_duration)
        self.dur.valueChanged.connect(self._update_calculated_duration)
        self.periods.valueChanged.connect(self._update_calculated_duration)

        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok |
            QDialogButtonBox.StandardButton.Cancel
        )
        buttons.accepted.connect(self._try_accept)
        buttons.rejected.connect(self.reject)
        form.addRow(buttons)

        self._update_length_mode()

    def _update_length_mode(self, *_):
        use_duration = self.duration_mode.currentIndex() == 0

        self.dur.setEnabled(use_duration)
        self.periods.setEnabled(not use_duration)

        self._update_calculated_duration()

    def _update_calculated_duration(self, *_):
        if self.duration_mode.currentIndex() == 0:
            duration = self.dur.value()
            periods = duration * self.freq.value()
            self.calculated_duration.setText(
                f"{duration:.6g} s ({periods:.4g} periods)"
            )
        else:
            duration = self.periods.value() / self.freq.value()
            self.calculated_duration.setText(
                f"{duration:.6g} s"
            )

    def _try_accept(self):
        if self.fs.value() < 2 * self.freq.value():
            QMessageBox.warning(
                self,
                "Sampling Theorem Violated",
                f"fs must be at least 2 x f.\n"
                f"Minimum fs for f = {self.freq.value()} Hz is "
                f"{2 * self.freq.value()} Hz."
            )
            return

        duration = self._get_duration()
        n_samples = round(self.fs.value() * duration)

        if n_samples < 1 or n_samples > 200_000:
            QMessageBox.warning(
                self,
                "Invalid Signal Length",
                "The generated signal must contain between "
                "1 and 200,000 samples. Adjust the duration, "
                "number of periods, or sampling frequency."
            )
            return

        self.accept()

    def _get_duration(self):
        if self.duration_mode.currentIndex() == 0:
            return self.dur.value()

        return self.periods.value() / self.freq.value()

    def values(self):
        return (
            self.kind,
            self.amp.value(),
            self.theta.value(),
            self.freq.value(),
            self.fs.value(),
            self._get_duration()
        )

class DSPMainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("DSP Signal Processing Tool")
        self.resize(1140, 780)
        self.setMinimumSize(920, 600)

        self.signals: List[Signal] = []
        self.result_signal: Optional[Signal] = None
        self.show_result: bool = True
        self.active_signal_name: Optional[str] = None
        self.fourier_spectrum: Optional[FourierSpectrum] = None

        self.registered_algorithms: List[DSPAlgorithm] = collect_algorithms()
        self.signal_widgets: Dict[str, dict] = {}
        self.param_inputs: Dict[str, QWidget] = {}

        self.current_operation_name: str = "None"
        self.procedural_steps: List[str] = []
        self.last_test_results: List[dict] = []

        self._init_ui()
        self._load_initial_signals()

    def showEvent(self, event):
        super().showEvent(event)
        if not getattr(self, "_ratio_applied", False):
            self._ratio_applied = True
            self._enforce_plot_ratio()

    def _enforce_plot_ratio(self):
        if hasattr(self, 'main_splitter'):
            total_h = self.main_splitter.height()
            if total_h > 150:
                h_plot = int(total_h * 0.60)
                self.main_splitter.setSizes([h_plot, total_h - h_plot])

    def _init_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        root_layout = QVBoxLayout(central)
        root_layout.setContentsMargins(10, 10, 10, 10)
        root_layout.setSpacing(6)

        self.tabs = QTabWidget()
        root_layout.addWidget(self.tabs)

        studio_tab = self._create_studio_tab()
        self.tabs.addTab(studio_tab, "Main")

        fourier_tab = self._create_fourier_tab()
        self.tabs.addTab(fourier_tab, "Fourier")

        test_tab = self._create_test_tab()
        self.tabs.addTab(test_tab, "Test")


        gen_menu = QMenu(self)
        gen_menu.setStyleSheet("""
            QMenu {
                background-color: #1e293b;
                color: white;
                border: 1px solid #64748b;
            }
            QMenu::item {
                color: white;
                padding: 6px 20px;
            }
            QMenu::item:selected {
                background-color: #2563eb;
                color: white;
            }
        """)
        act_sin = gen_menu.addAction("Sine wave")
        act_sin.triggered.connect(lambda _: self._on_generate_signal("sin"))
        act_cos = gen_menu.addAction("Cosine wave")
        act_cos.triggered.connect(lambda _: self._on_generate_signal("cos"))
        self.btn_generate_signal = QPushButton("Generate Signal")
        self.btn_generate_signal.setObjectName("GenerateSignalButton")
        self.btn_generate_signal.setMenu(gen_menu)
        self.tabs.setCornerWidget(
            self.btn_generate_signal, Qt.Corner.TopRightCorner
        )

    def _create_studio_tab(self) -> QWidget:
        container = QWidget()
        layout = QVBoxLayout(container)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        self.main_splitter = QSplitter(Qt.Orientation.Vertical)
        self.main_splitter.setChildrenCollapsible(False)
        self.main_splitter.setHandleWidth(5)

        viz_card = self._create_visualization_card()
        viz_card.setMinimumHeight(220)
        self.main_splitter.addWidget(viz_card)

        bottom_container = QWidget()
        bottom_row = QHBoxLayout(bottom_container)
        bottom_row.setContentsMargins(0, 8, 0, 0)
        bottom_row.setSpacing(10)

        bottom_row.addWidget(self._create_details_card(), stretch=4)
        bottom_row.addWidget(self._create_operations_card(), stretch=6)

        self.main_splitter.addWidget(bottom_container)
        self.main_splitter.setStretchFactor(0, 60)
        self.main_splitter.setStretchFactor(1, 40)

        layout.addWidget(self.main_splitter)
        return container

    def _create_fourier_tab(self) -> QWidget:
        container = QWidget()
        layout = QVBoxLayout(container)
        layout.setContentsMargins(8, 8, 8, 8)
        layout.setSpacing(10)

        controls = QFrame()
        controls.setProperty("class", "CardWidget")
        controls_layout = QVBoxLayout(controls)
        controls_layout.setContentsMargins(14, 12, 14, 12)
        controls_layout.setSpacing(8)

        title = QLabel("Fourier Analysis")
        title.setProperty("class", "CardHeader")
        controls_layout.addWidget(title)

        signal_row = QHBoxLayout()
        signal_row.addWidget(QLabel("Input signal:"))
        self.combo_fourier_signal = QComboBox()
        signal_row.addWidget(self.combo_fourier_signal, stretch=1)

        signal_row.addWidget(QLabel("Sampling frequency (Hz):"))
        self.spin_fourier_fs = QDoubleSpinBox()
        self.spin_fourier_fs.setDecimals(6)
        self.spin_fourier_fs.setRange(0.000001, 1_000_000_000_000.0)
        self.spin_fourier_fs.setValue(1.0)
        self.spin_fourier_fs.setFixedWidth(130)
        signal_row.addWidget(self.spin_fourier_fs)
        self.combo_fourier_signal.currentIndexChanged.connect(
            self._on_fourier_signal_changed
        )
        controls_layout.addLayout(signal_row)

        actions_row = QHBoxLayout()
        actions_row.addStretch()
        self.btn_fourier_dft = QPushButton("Compute DFT")
        self.btn_fourier_dft.setObjectName("PrimaryButton")
        self.btn_fourier_dft.clicked.connect(self._on_fourier_dft_clicked)
        actions_row.addWidget(self.btn_fourier_dft)

        self.btn_fourier_load_spectrum = QPushButton("Load Amplitude/Phase File")
        self.btn_fourier_load_spectrum.setToolTip(
            "Load one amplitude/phase-radians pair per row; the sampling "
            "frequency above sets the frequency axis."
        )
        self.btn_fourier_load_spectrum.clicked.connect(
            self._on_fourier_load_spectrum_clicked
        )
        actions_row.addWidget(self.btn_fourier_load_spectrum)

        self.btn_fourier_idft = QPushButton("Reconstruct with IDFT")
        self.btn_fourier_idft.clicked.connect(self._on_fourier_idft_clicked)
        actions_row.addWidget(self.btn_fourier_idft)
        actions_row.addStretch()
        controls_layout.addLayout(actions_row)
        layout.addWidget(controls)

        chart_card = QFrame()
        chart_card.setProperty("class", "CardWidget")
        chart_layout = QVBoxLayout(chart_card)
        chart_layout.setContentsMargins(10, 8, 10, 8)
        self.fourier_canvas = FourierCanvas(self)
        chart_layout.addWidget(self.fourier_canvas)
        layout.addWidget(chart_card, stretch=1)

        self.lbl_fourier_status = QLabel(
            "Select a signal and enter its sampling frequency to compute the DFT."
        )
        self.lbl_fourier_status.setObjectName("StatusBadge")
        layout.addWidget(self.lbl_fourier_status)
        return container

    def _create_visualization_card(self) -> QWidget:
        card = QFrame()
        card.setProperty("class", "CardWidget")
        layout = QVBoxLayout(card)
        layout.setContentsMargins(14, 10, 14, 10)
        layout.setSpacing(8)

        hdr = QHBoxLayout()
        title = QLabel("Signal Visualization")
        title.setProperty("class", "CardHeader")
        hdr.addWidget(title)
        hdr.addStretch()

        self.combo_repr = QComboBox()
        self.combo_repr.addItems(["Discrete", "Continuous"])
        self.combo_repr.currentTextChanged.connect(self._set_representation)
        hdr.addWidget(self.combo_repr)

        self.btn_stems = QPushButton("Stems: ON")
        self.btn_stems.setCheckable(True)
        self.btn_stems.setChecked(True)
        self.btn_stems.clicked.connect(self._toggle_stems)
        hdr.addWidget(self.btn_stems)

        self.btn_lines = QPushButton("Lines: ON")
        self.btn_lines.setCheckable(True)
        self.btn_lines.setChecked(True)
        self.btn_lines.clicked.connect(self._toggle_lines)
        hdr.addWidget(self.btn_lines)

        self.btn_grid = QPushButton("Grid: ON")
        self.btn_grid.setCheckable(True)
        self.btn_grid.setChecked(True)
        self.btn_grid.clicked.connect(self._toggle_grid)
        hdr.addWidget(self.btn_grid)

        layout.addLayout(hdr)

        self.canvas = SignalCanvas(self)
        self._set_representation("Discrete")
        layout.addWidget(self.canvas)
        return card

    def _set_representation(self, mode):
        cont = (mode == "Continuous")
        self.canvas.continuous = cont
        self.canvas.show_stems = not cont
        self.canvas.show_lines = cont
        self.btn_stems.setChecked(not cont)
        self.btn_stems.setText("Stems: OFF" if cont else "Stems: ON")
        self.btn_lines.setChecked(cont)
        self.btn_lines.setText("Lines: ON" if cont else "Lines: OFF")
        if hasattr(self, "btn_save_result"):  # skip during initial UI construction
            self._update_views()

    def _create_details_card(self) -> QWidget:
        card = QFrame()
        card.setProperty("class", "CardWidget")
        layout = QVBoxLayout(card)
        layout.setContentsMargins(14, 12, 14, 12)
        layout.setSpacing(8)

        self.lbl_details_title = QLabel("Signal Details")
        self.lbl_details_title.setProperty("class", "CardHeader")
        layout.addWidget(self.lbl_details_title)

        self.table_details = QTableWidget()
        self.table_details.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table_details.verticalHeader().setVisible(False)
        self.table_details.setAlternatingRowColors(True)
        layout.addWidget(self.table_details)
        return card

    def _create_operations_card(self) -> QWidget:
        card = QFrame()
        card.setProperty("class", "CardWidget")
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(10, 10, 10, 10)
        card_layout.setSpacing(6)

        title = QLabel("Operations")
        title.setProperty("class", "CardHeader")
        card_layout.addWidget(title)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)

        content = QWidget()
        layout = QVBoxLayout(content)
        layout.setContentsMargins(2, 2, 6, 2)
        layout.setSpacing(6)

        lbl_signals = QLabel("Signals (Click to Select, Check to Show/Hide)")
        lbl_signals.setStyleSheet("font-weight: 600; font-size: 12px; color: #334155; margin-bottom: 2px;")
        layout.addWidget(lbl_signals)

        sig_box = QFrame()
        sig_box.setObjectName("SignalsContainerBox")
        self.sig_box_layout = QVBoxLayout(sig_box)
        self.sig_box_layout.setContentsMargins(6, 6, 6, 6)
        self.sig_box_layout.setSpacing(4)

        self.signals_scroll = QScrollArea()
        self.signals_scroll.setWidgetResizable(True)
        self.signals_scroll.setFrameShape(QFrame.Shape.NoFrame)
        self.signals_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.signals_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)

        self.signals_container = QWidget()
        self.signals_container_layout = QVBoxLayout(self.signals_container)
        self.signals_container_layout.setContentsMargins(0, 0, 0, 0)
        self.signals_container_layout.setSpacing(3)
        self.signals_container_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.signals_scroll.setWidget(self.signals_container)
        self.signals_scroll.setMinimumHeight(65)
        self.signals_scroll.setMaximumHeight(115)
        self.sig_box_layout.addWidget(self.signals_scroll)

        sig_btn_layout = QHBoxLayout()
        btn_add = QPushButton("+ Add Signal (.txt)")
        btn_add.clicked.connect(self._on_load_signal_clicked)
        btn_remove = QPushButton("Remove")
        btn_remove.setObjectName("DangerButton")
        btn_remove.clicked.connect(self._on_remove_signal_clicked)
        sig_btn_layout.addWidget(btn_add)
        sig_btn_layout.addWidget(btn_remove)
        self.sig_box_layout.addLayout(sig_btn_layout)

        layout.addWidget(sig_box)

        self.lbl_active_signal = QLabel("Target Signal: None")
        self.lbl_active_signal.setObjectName("ActiveSignalBanner")
        layout.addWidget(self.lbl_active_signal)

        op_row = QHBoxLayout()
        lbl_op = QLabel("Operation:")
        lbl_op.setStyleSheet("font-weight: 600; color: #334155;")
        op_row.addWidget(lbl_op)
        self.combo_op = QComboBox()

        for algo in self.registered_algorithms:
            self.combo_op.addItem(algo.name, algo)

        self.combo_op.currentIndexChanged.connect(self._on_operation_changed)
        op_row.addWidget(self.combo_op)
        layout.addLayout(op_row)

        lbl_params = QLabel("Operation Parameters")
        lbl_params.setStyleSheet("font-weight: 600; font-size: 12px; color: #334155; margin-top: 4px; margin-bottom: 2px;")
        layout.addWidget(lbl_params)

        self.param_box = QFrame()
        self.param_box.setObjectName("ParamContainerBox")
        self.param_box_layout = QVBoxLayout(self.param_box)
        self.param_box_layout.setContentsMargins(8, 8, 8, 8)
        self.param_box_layout.setSpacing(6)

        self.widget_two_signals = QWidget()
        two_layout = QGridLayout(self.widget_two_signals)
        two_layout.setContentsMargins(0, 0, 0, 0)
        two_layout.addWidget(QLabel("First Signal (A):"), 0, 0)
        self.combo_sig_a = QComboBox()
        two_layout.addWidget(self.combo_sig_a, 0, 1)
        two_layout.addWidget(QLabel("Second Signal (B):"), 1, 0)
        self.combo_sig_b = QComboBox()
        two_layout.addWidget(self.combo_sig_b, 1, 1)
        self.param_box_layout.addWidget(self.widget_two_signals)

        self.widget_addition_signals = QWidget()
        add_layout = QVBoxLayout(self.widget_addition_signals)
        add_layout.setContentsMargins(0, 0, 0, 0)
        add_layout.setSpacing(4)

        lbl_add_title = QLabel("Signals to Add:")
        lbl_add_title.setStyleSheet("font-weight: 600; font-size: 11px; color: #334155;")
        add_layout.addWidget(lbl_add_title)

        add_input_row = QHBoxLayout()
        self.combo_add_signal = QComboBox()
        self.btn_add_to_sum = QPushButton("+ Add")
        self.btn_add_to_sum.clicked.connect(self._on_add_signal_to_addition_list)
        self.btn_add_all_to_sum = QPushButton("Add All")
        self.btn_add_all_to_sum.clicked.connect(self._add_all_to_addition_list)
        add_input_row.addWidget(self.combo_add_signal, stretch=1)
        add_input_row.addWidget(self.btn_add_to_sum)
        add_input_row.addWidget(self.btn_add_all_to_sum)
        add_layout.addLayout(add_input_row)

        self.list_addition_signals = QListWidget()
        self.list_addition_signals.setMinimumHeight(65)
        self.list_addition_signals.setMaximumHeight(85)
        self.list_addition_signals.itemDoubleClicked.connect(lambda _: self._remove_selected_addition_signal())
        add_layout.addWidget(self.list_addition_signals)

        add_actions_row = QHBoxLayout()
        self.btn_remove_addition_signal = QPushButton("Remove")
        self.btn_remove_addition_signal.clicked.connect(self._remove_selected_addition_signal)
        self.btn_clear_addition_signals = QPushButton("Clear")
        self.btn_clear_addition_signals.clicked.connect(self._clear_addition_signals)
        self.lbl_addition_count = QLabel("0 signals in sum")
        self.lbl_addition_count.setStyleSheet("color: #64748b; font-size: 11px;")
        add_actions_row.addWidget(self.btn_remove_addition_signal)
        add_actions_row.addWidget(self.btn_clear_addition_signals)
        add_actions_row.addStretch()
        add_actions_row.addWidget(self.lbl_addition_count)
        add_layout.addLayout(add_actions_row)

        self.param_box_layout.addWidget(self.widget_addition_signals)

        self.widget_quantization = QWidget()
        quant_layout = QVBoxLayout(self.widget_quantization)
        quant_layout.setContentsMargins(0, 0, 0, 0)
        quant_layout.setSpacing(6)

        mode_row = QHBoxLayout()
        self.radio_quant_bits = QRadioButton("Number of Bits")
        self.radio_quant_levels = QRadioButton("Number of Levels")
        self.radio_quant_bits.setChecked(True)
        mode_row.addWidget(self.radio_quant_bits)
        mode_row.addWidget(self.radio_quant_levels)
        quant_layout.addLayout(mode_row)

        inputs_grid = QGridLayout()
        inputs_grid.setContentsMargins(0, 0, 0, 0)
        inputs_grid.setSpacing(6)

        inputs_grid.addWidget(QLabel("Bits (B):"), 0, 0)
        self.spin_quant_bits = QSpinBox()
        self.spin_quant_bits.setRange(1, 16)
        self.spin_quant_bits.setValue(3)
        self.spin_quant_bits.setFixedWidth(90)
        inputs_grid.addWidget(self.spin_quant_bits, 0, 1)

        inputs_grid.addWidget(QLabel("Levels (L):"), 1, 0)
        self.spin_quant_levels = QSpinBox()
        self.spin_quant_levels.setRange(2, 65536)
        self.spin_quant_levels.setValue(8)
        self.spin_quant_levels.setFixedWidth(90)
        self.spin_quant_levels.setEnabled(False)
        inputs_grid.addWidget(self.spin_quant_levels, 1, 1)

        quant_layout.addLayout(inputs_grid)

        self.lbl_quant_derived = QLabel("Derived: 8 levels")
        self.lbl_quant_derived.setStyleSheet("color: #2563eb; font-weight: 600; font-size: 11px;")
        quant_layout.addWidget(self.lbl_quant_derived)

        self.radio_quant_bits.toggled.connect(self._on_quant_mode_changed)
        self.spin_quant_bits.valueChanged.connect(self._on_quant_bits_changed)
        self.spin_quant_levels.valueChanged.connect(self._on_quant_levels_changed)

        self.param_box_layout.addWidget(self.widget_quantization)

        self.dynamic_params_container = QWidget()
        self.dynamic_params_layout = QVBoxLayout(self.dynamic_params_container)
        self.dynamic_params_layout.setContentsMargins(0, 0, 0, 0)
        self.dynamic_params_layout.setSpacing(6)
        self.param_box_layout.addWidget(self.dynamic_params_container)

        layout.addWidget(self.param_box)

        self.btn_apply = QPushButton("Apply Operation")
        self.btn_apply.setObjectName("PrimaryButton")
        self.btn_apply.clicked.connect(self._on_apply_operation_clicked)
        layout.addWidget(self.btn_apply)

        res_btn_layout = QHBoxLayout()
        self.btn_save_result = QPushButton("Save Result (.txt)")
        self.btn_save_result.clicked.connect(self._on_save_result_clicked)
        self.btn_save_result.setEnabled(False)

        self.btn_add_error_sig = QPushButton("+ Add Error Signal")
        self.btn_add_error_sig.clicked.connect(self._on_add_error_sig_clicked)
        self.btn_add_error_sig.setEnabled(False)

        self.btn_clear_result = QPushButton("Clear Result")
        self.btn_clear_result.setObjectName("DangerButton")
        self.btn_clear_result.clicked.connect(self._on_clear_result_clicked)
        self.btn_clear_result.setEnabled(False)

        res_btn_layout.addWidget(self.btn_save_result)
        res_btn_layout.addWidget(self.btn_add_error_sig)
        res_btn_layout.addWidget(self.btn_clear_result)
        layout.addLayout(res_btn_layout)

        self.btn_save_coefficients = QPushButton("Save FIR Coefficients (.txt)")
        self.btn_save_coefficients.clicked.connect(self._on_save_coefficients_clicked)
        self.btn_save_coefficients.setEnabled(False)
        layout.addWidget(self.btn_save_coefficients)

        self.lbl_status_badge = QLabel("Ready.")
        self.lbl_status_badge.setObjectName("StatusBadge")
        layout.addWidget(self.lbl_status_badge)

        scroll.setWidget(content)
        card_layout.addWidget(scroll)

        self._on_operation_changed(self.combo_op.currentIndex())
        return card

    def _create_test_tab(self) -> QWidget:
        container = QWidget()
        layout = QHBoxLayout(container)
        layout.setContentsMargins(8, 8, 8, 8)
        layout.setSpacing(10)

        left_card = QFrame()
        left_card.setProperty("class", "CardWidget")
        left_layout = QVBoxLayout(left_card)
        left_layout.setContentsMargins(14, 12, 14, 12)
        left_layout.setSpacing(10)

        suite_row = QHBoxLayout()
        lbl_test_title = QLabel("Lab Verification")
        lbl_test_title.setProperty("class", "CardHeader")
        suite_row.addWidget(lbl_test_title)
        suite_row.addStretch()

        self.combo_test_suite = QComboBox()
        self.combo_test_suite.addItems(
            ["All Labs", "Lab 1", "Lab 3", "Lab 5", "Lab 6", "Correlation", "FIR Filtering"]
        )
        suite_row.addWidget(self.combo_test_suite)
        left_layout.addLayout(suite_row)

        btn_run_all = QPushButton("Run Tests")
        btn_run_all.setObjectName("PrimaryButton")
        btn_run_all.clicked.connect(self._run_all_tests)
        left_layout.addWidget(btn_run_all)

        self.table_test_results = QTableWidget()
        self.table_test_results.setColumnCount(3)
        self.table_test_results.setHorizontalHeaderLabels(["Test Case", "Status", "Message"])
        self.table_test_results.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
        self.table_test_results.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeMode.ResizeToContents)
        self.table_test_results.horizontalHeader().setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
        self.table_test_results.verticalHeader().setVisible(False)
        self.table_test_results.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table_test_results.itemSelectionChanged.connect(self._on_test_row_selected)
        left_layout.addWidget(self.table_test_results)

        btn_load_to_main = QPushButton("Load Selected Result into Main")
        btn_load_to_main.clicked.connect(self._load_test_to_main)
        left_layout.addWidget(btn_load_to_main)

        layout.addWidget(left_card, stretch=5)

        right_card = QFrame()
        right_card.setProperty("class", "CardWidget")
        right_layout = QVBoxLayout(right_card)
        right_layout.setContentsMargins(14, 12, 14, 12)
        right_layout.setSpacing(10)

        lbl_viz_title = QLabel("Test Signal Visualization")
        lbl_viz_title.setProperty("class", "CardHeader")
        right_layout.addWidget(lbl_viz_title)

        self.test_canvas = SignalCanvas(self)
        right_layout.addWidget(self.test_canvas, stretch=6)

        lbl_log = QLabel("Test Output Log")
        lbl_log.setStyleSheet("font-weight: 600; font-size: 12px; color: #334155;")
        right_layout.addWidget(lbl_log)

        self.txt_test_log = QTextEdit()
        self.txt_test_log.setReadOnly(True)
        self.txt_test_log.setStyleSheet("background-color: #f8fafc; font-size: 12px; border: 1px solid #e2e8f0; border-radius: 4px;")
        right_layout.addWidget(self.txt_test_log, stretch=4)

        layout.addWidget(right_card, stretch=5)
        return container

    def _run_all_tests(self):
        sel = self.combo_test_suite.currentText()
        if "Lab 1" in sel and "All" not in sel:
            suite = "lab1"
        elif "Lab 3" in sel and "All" not in sel:
            suite = "lab3"
        elif "Lab 5" in sel and "All" not in sel:
            suite = "lab5"
        elif "Lab 6" in sel and "All" not in sel:
            suite = "lab6"
        elif sel == "Correlation":
            suite = "correlation"
        elif sel == "FIR Filtering":
            suite = "fir"
        else:
            suite = "all"

        self.last_test_results = run_all_lab_tests(suite)
        self.table_test_results.setRowCount(len(self.last_test_results))

        log_lines = []
        for row, res in enumerate(self.last_test_results):
            item_name = QTableWidgetItem(res["name"])
            self.table_test_results.setItem(row, 0, item_name)

            status_text = "PASSED" if res["passed"] else "FAILED"
            item_status = QTableWidgetItem(status_text)
            item_status.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            item_status.setForeground(QColor("#16a34a" if res["passed"] else "#dc2626"))
            font = item_status.font()
            font.setBold(True)
            item_status.setFont(font)
            self.table_test_results.setItem(row, 1, item_status)

            item_msg = QTableWidgetItem(res["message"])
            self.table_test_results.setItem(row, 2, item_msg)

            log_lines.append(f"[{status_text}] {res['name']}: {res['message']}")

        self.txt_test_log.setPlainText("\n".join(log_lines))

        if self.last_test_results:
            self.table_test_results.selectRow(0)
            self._on_test_row_selected()

    def _on_test_row_selected(self):
        selected = self.table_test_results.selectedItems()
        if not selected or not hasattr(self, 'last_test_results'):
            return
        row = self.table_test_results.currentRow()
        if 0 <= row < len(self.last_test_results):
            data = self.last_test_results[row]
            res_sig = data.get("result_signal")
            s1 = data.get("s1")
            s2 = data.get("s2")

            vis = []
            if s1:
                vis.append(s1)
            if s2 and ("Signal2" in data["name"] or data["name"].startswith(("Correlation -", "FIR -"))):
                vis.append(s2)

            self.test_canvas.plot_signals(vis, res_sig, show_result=(res_sig is not None))

    def _load_test_to_main(self):
        selected = self.table_test_results.selectedItems()
        if not selected or not hasattr(self, 'last_test_results'):
            return
        row = self.table_test_results.currentRow()
        if 0 <= row < len(self.last_test_results):
            data = self.last_test_results[row]
            res_sig = data.get("result_signal")
            s1 = data.get("s1")
            s2 = data.get("s2")

            self.signals = []
            if s1:
                self.signals.append(s1.copy())
            if s2 and ("Signal2" in data["name"] or data["name"].startswith(("Correlation -", "FIR -"))):
                self.signals.append(s2.copy())

            if res_sig and hasattr(res_sig, "quantization_data"):
                alias_base = s1.alias if s1 else "X"
                q_sig = res_sig.copy(
                    new_name=f"{alias_base}_Quantized",
                    new_alias=f"{alias_base}_Q"
                )
                self.signals.append(q_sig)
                self.result_signal = None
                self.active_signal_name = q_sig.name
            else:
                self.result_signal = res_sig.copy(new_name="Result") if res_sig else None
                if self.signals:
                    self.active_signal_name = self.signals[0].name

            self.current_operation_name = data["name"]
            self.procedural_steps = [data["message"]]
            self._rebuild_signals_ui()
            self._update_views()
            self.tabs.setCurrentIndex(0)

    def _on_add_signal_to_addition_list(self):
        sig = self.combo_add_signal.currentData()
        if not sig:
            return
        item = QListWidgetItem(f"{sig.name} ({sig.alias}) - {sig.n_samples} samples")
        item.setData(Qt.ItemDataRole.UserRole, sig)
        self.list_addition_signals.addItem(item)
        self._update_addition_count_label()

    def _add_all_to_addition_list(self):
        for sig in self.signals:
            item = QListWidgetItem(f"{sig.name} ({sig.alias}) - {sig.n_samples} samples")
            item.setData(Qt.ItemDataRole.UserRole, sig)
            self.list_addition_signals.addItem(item)
        self._update_addition_count_label()

    def _remove_selected_addition_signal(self):
        row = self.list_addition_signals.currentRow()
        if row >= 0:
            self.list_addition_signals.takeItem(row)
            self._update_addition_count_label()

    def _clear_addition_signals(self):
        self.list_addition_signals.clear()
        self._update_addition_count_label()

    def _update_addition_count_label(self):
        count = self.list_addition_signals.count()
        self.lbl_addition_count.setText(f"{count} signal{'s' if count != 1 else ''} in sum")

    def _on_operation_changed(self, index: int):
        data = self.combo_op.currentData()
        if not data:
            return

        while self.dynamic_params_layout.count():
            item = self.dynamic_params_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
        self.param_inputs = {}

        algo: DSPAlgorithm = data

        if algo.category in ("conversion", "quantization"):
            self.widget_quantization.setVisible(True)
            self.widget_addition_signals.setVisible(False)
            self.widget_two_signals.setVisible(False)
            self._on_quant_mode_changed()
        elif algo.category == "multi_signals":
            self.widget_quantization.setVisible(False)
            self.widget_addition_signals.setVisible(True)
            self.widget_two_signals.setVisible(False)
        elif algo.category == "two_signals":
            self.widget_quantization.setVisible(False)
            self.widget_addition_signals.setVisible(False)
            self.widget_two_signals.setVisible(True)
        else:
            self.widget_quantization.setVisible(False)
            self.widget_addition_signals.setVisible(False)
            self.widget_two_signals.setVisible(False)

        if algo.params:
            self.dynamic_params_container.setVisible(True)
            for param in algo.params:
                row = QWidget()
                row_l = QHBoxLayout(row)
                row_l.setContentsMargins(0, 0, 0, 0)

                lbl = QLabel(param.label)
                row_l.addWidget(lbl)
                row_l.addStretch()

                if param.param_type == "float":
                    lo = param.min_value if param.min_value is not None else -10000.0
                    hi = param.max_value if param.max_value is not None else 10000.0
                    spin = QDoubleSpinBox()
                    spin.setDecimals(6 if algo.name in ("FIR Filtering", "Time Delay") else 2)
                    spin.setRange(lo, hi)
                    spin.setValue(float(param.default_value))
                    spin.setSingleStep(param.step if param.step is not None else 0.5)
                    spin.setMinimumWidth(100)
                    row_l.addWidget(spin)
                    self.param_inputs[param.name] = spin

                elif param.param_type == "int":
                    lo = int(param.min_value) if param.min_value is not None else -1000
                    hi = int(param.max_value) if param.max_value is not None else 1000
                    spin_int = QSpinBox()
                    spin_int.setRange(lo, hi)
                    spin_int.setValue(int(param.default_value))
                    spin_int.setSingleStep(int(param.step) if param.step is not None else 1)
                    spin_int.setFixedWidth(100)
                    row_l.addWidget(spin_int)
                    self.param_inputs[param.name] = spin_int
                elif param.param_type == "choice":
                    combo = QComboBox()
                    combo.addItems(param.options)
                    if param.default_value in param.options:
                        combo.setCurrentText(str(param.default_value))
                    row_l.addWidget(combo)
                    self.param_inputs[param.name] = combo

                elif param.param_type == "bool":
                    chk = QCheckBox()
                    chk.setChecked(bool(param.default_value))
                    row_l.addWidget(chk)
                    self.param_inputs[param.name] = chk

                self.dynamic_params_layout.addWidget(row)
            if algo.name == "FIR Filtering":
                filter_type = self.param_inputs["filter_type"]
                f2 = self.param_inputs["f2"]
                filter_type.currentTextChanged.connect(lambda text: f2.setEnabled(text in ("Band Pass", "Band Stop")))
                f2.setEnabled(filter_type.currentText() in ("Band Pass", "Band Stop"))
        else:
            self.dynamic_params_container.setVisible(False)

    def _get_dynamic_param_values(self) -> Dict[str, Any]:
        vals = {}
        for name, widget in self.param_inputs.items():
            if isinstance(widget, (QDoubleSpinBox, QSpinBox)):
                vals[name] = widget.value()
            elif isinstance(widget, QComboBox):
                vals[name] = widget.currentText()
            elif isinstance(widget, QCheckBox):
                vals[name] = widget.isChecked()
        return vals

    def _on_quant_mode_changed(self):
        use_bits = self.radio_quant_bits.isChecked()
        self.spin_quant_bits.setEnabled(use_bits)
        self.spin_quant_levels.setEnabled(not use_bits)
        if use_bits:
            self._on_quant_bits_changed(self.spin_quant_bits.value())
        else:
            self._on_quant_levels_changed(self.spin_quant_levels.value())

    def _on_quant_bits_changed(self, val):
        if self.radio_quant_bits.isChecked():
            levels = 2 ** val
            self.lbl_quant_derived.setText(f"Derived: {levels} levels")

    def _on_quant_levels_changed(self, val):
        if self.radio_quant_levels.isChecked():
            bits = math.ceil(math.log2(val)) if val > 0 else 1
            self.lbl_quant_derived.setText(f"Derived: {bits} bits")

    def _on_add_error_sig_clicked(self):
        active_sig = self._get_active_signal()
        target = None
        if active_sig and hasattr(active_sig, "error_signal") and active_sig.error_signal:
            target = active_sig
        elif self.result_signal and hasattr(self.result_signal, "error_signal") and self.result_signal.error_signal:
            target = self.result_signal
        if target:
            err_sig = target.error_signal.copy()
            self.signals.append(err_sig)
            self.lbl_status_badge.setText(f"Added error signal '{err_sig.name}' to signals.")
            self._rebuild_signals_ui()
            self._update_views()

    def _rebuild_signals_ui(self):
        prev_states = {}
        for name, data in self.signal_widgets.items():
            if "chk" in data:
                prev_states[name] = data["chk"].isChecked()

        while self.signals_container_layout.count():
            item = self.signals_container_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        self.signal_widgets = {}
        letters = ['X', 'Y', 'Z', 'W', 'A', 'B', 'C', 'D', 'E']

        for i, sig in enumerate(self.signals):
            if not sig.alias or sig.alias.startswith('S') or len(sig.alias) > 3:
                sig.alias = letters[i] if i < len(letters) else f"S{i+1}"

            row = self._create_signal_row(
                name=sig.name,
                alias=sig.alias,
                color=PALETTE[i % len(PALETTE)],
                is_result=False,
                was_checked=prev_states.get(sig.name, True)
            )
            self.signals_container_layout.addWidget(row)

        if self.result_signal is not None:
            res_row = self._create_signal_row(
                name=self.result_signal.name,
                alias="R",
                color=COLOR_RESULT,
                is_result=True,
                was_checked=self.show_result
            )
            self.signals_container_layout.addWidget(res_row)

        self.combo_sig_a.clear()
        self.combo_sig_b.clear()
        self.combo_add_signal.clear()
        for sig in self.signals:
            self.combo_sig_a.addItem(f"{sig.name} ({sig.alias})", sig)
            self.combo_sig_b.addItem(f"{sig.name} ({sig.alias})", sig)
            self.combo_add_signal.addItem(f"{sig.name} ({sig.alias})", sig)
        if len(self.signals) >= 2:
            self.combo_sig_b.setCurrentIndex(1)
        self._update_fourier_signal_choices()

        for i in range(self.list_addition_signals.count() - 1, -1, -1):
            item = self.list_addition_signals.item(i)
            sig = item.data(Qt.ItemDataRole.UserRole)
            if sig not in self.signals:
                self.list_addition_signals.takeItem(i)

        if self.list_addition_signals.count() == 0 and len(self.signals) >= 2:
            self._add_all_to_addition_list()
        else:
            self._update_addition_count_label()

        if not self.active_signal_name or not self._get_signal_by_name(self.active_signal_name):
            if self.signals:
                self._set_active_signal(self.signals[0].name)
            elif self.result_signal:
                self._set_active_signal(self.result_signal.name)
            else:
                self.active_signal_name = None
                self.lbl_active_signal.setText("Target Signal: None")
        else:
            self._set_active_signal(self.active_signal_name)

    def _update_fourier_signal_choices(self):
        if not hasattr(self, "combo_fourier_signal"):
            return
        previous = self.combo_fourier_signal.currentData()
        previous_name = previous.name if previous is not None else None
        choices = list(self.signals)
        if self.result_signal is not None and not any(
            signal is self.result_signal for signal in choices
        ):
            choices.append(self.result_signal)

        self.combo_fourier_signal.clear()
        for signal in choices:
            self.combo_fourier_signal.addItem(
                f"{signal.name} ({signal.alias})", signal
            )
        if previous_name:
            index = self.combo_fourier_signal.findText(
                next(
                    (f"{signal.name} ({signal.alias})" for signal in choices
                     if signal.name == previous_name),
                    ""
                )
            )
            if index >= 0:
                self.combo_fourier_signal.setCurrentIndex(index)

    def _create_signal_row(self, name: str, alias: str, color: str, is_result: bool, was_checked: bool) -> QFrame:
        frame = QFrame()
        frame.setStyleSheet("QFrame { background-color: #ffffff; border: 1px solid #e2e8f0; border-radius: 5px; }")
        row_l = QHBoxLayout(frame)
        row_l.setContentsMargins(6, 3, 6, 3)
        row_l.setSpacing(6)

        chk = QCheckBox()
        chk.setChecked(was_checked)
        if is_result:
            chk.toggled.connect(self._on_result_visibility_toggled)
        else:
            chk.toggled.connect(lambda _: self._update_views())
        row_l.addWidget(chk)

        swatch = QFrame()
        swatch.setFixedSize(10, 10)
        swatch.setStyleSheet(f"background-color: {color}; border-radius: 5px; border: none;")
        row_l.addWidget(swatch)

        btn = QPushButton(f"{name} ({alias})")
        btn.setStyleSheet(f"QPushButton {{ text-align: left; border: none; background: transparent; color: {color}; font-weight: 600; padding: 2px 4px; }} QPushButton:hover {{ background-color: #f1f5f9; }}")
        btn.clicked.connect(lambda _, n=name: self._set_active_signal(n))
        row_l.addWidget(btn, stretch=1)

        self.signal_widgets[name] = {"frame": frame, "chk": chk, "btn": btn, "is_result": is_result}
        return frame

    def _set_active_signal(self, name: str):
        self.active_signal_name = name

        for sig_name, data in self.signal_widgets.items():
            frame = data["frame"]
            if sig_name == name:
                frame.setStyleSheet("QFrame { background-color: #eff6ff; border: 1.5px solid #2563eb; border-radius: 5px; }")
            else:
                frame.setStyleSheet("QFrame { background-color: #ffffff; border: 1px solid #e2e8f0; border-radius: 5px; }")

        sig = self._get_signal_by_name(name)
        if sig:
            self.lbl_active_signal.setText(f"Target Signal: {sig.name} ({sig.alias})")
            for i in range(self.combo_sig_a.count()):
                if self.combo_sig_a.itemData(i) == sig:
                    self.combo_sig_a.setCurrentIndex(i)
                    break
        else:
            self.lbl_active_signal.setText(f"Target Signal: {name}")

        self._update_details_table()

    def _get_signal_by_name(self, name: str) -> Optional[Signal]:
        for s in self.signals:
            if s.name == name or s.alias == name:
                return s
        if self.result_signal and (self.result_signal.name == name or name == "Result"):
            return self.result_signal
        return None

    def _get_active_signal(self) -> Optional[Signal]:
        if self.active_signal_name:
            sig = self._get_signal_by_name(self.active_signal_name)
            if sig:
                return sig
        visible = self._get_visible_signals()
        if visible:
            return visible[0]
        if self.signals:
            return self.signals[0]
        return self.result_signal

    def _on_result_visibility_toggled(self, checked: bool):
        self.show_result = checked
        self._update_views()

    def _get_visible_signals(self) -> List[Signal]:
        visible = []
        for sig in self.signals:
            if sig.name in self.signal_widgets:
                if self.signal_widgets[sig.name]["chk"].isChecked():
                    visible.append(sig)
            else:
                visible.append(sig)
        return visible

    def _update_views(self):
        visible_signals = self._get_visible_signals()
        effective_result = self.result_signal if (self.result_signal is not None and self.show_result) else None
        fast = getattr(effective_result, "fast_result", None)
        if fast is not None and getattr(effective_result, "direct_result", None) is not None:
         fast.name, fast.alias = "DFT method", "F2"
         fast.fs = effective_result.fs
         visible_signals = visible_signals + [fast]

        self.canvas.plot_signals(visible_signals, effective_result, show_result=self.show_result)
        self._update_details_table()

        has_result = (self.result_signal is not None)
        self.btn_save_result.setEnabled(has_result)
        self.btn_save_coefficients.setEnabled(has_result and hasattr(self.result_signal, "filter_coefficients"))
        self.btn_clear_result.setEnabled(has_result)
        if hasattr(self, 'btn_add_error_sig'):
            active_sig = self._get_active_signal()
            has_error = (
                (active_sig and hasattr(active_sig, "error_signal") and active_sig.error_signal is not None)
                or (self.result_signal and hasattr(self.result_signal, "error_signal") and self.result_signal.error_signal is not None)
            )
            self.btn_add_error_sig.setEnabled(bool(has_error))

    def _update_details_table(self):
        target_sig = self._get_active_signal()
        if target_sig is None or target_sig.n_samples == 0:
            if hasattr(self, 'lbl_details_title'):
                self.lbl_details_title.setText("Signal Details")
            self.table_details.setRowCount(0)
            self.table_details.setColumnCount(0)
            return

        if hasattr(self, 'lbl_details_title'):
            self.lbl_details_title.setText(f"Signal Details: {target_sig.name} ({target_sig.alias})")

        qdata = getattr(target_sig, "quantization_data", None)
        if qdata:
            headers = ["Index (n)", "x(n)", "Interval", "Encoded", "Quantized x̂(n)", "Error e(n)"]
            self.table_details.setColumnCount(6)
            self.table_details.setHorizontalHeaderLabels(headers)
            self.table_details.setRowCount(target_sig.n_samples)

            orig_samples = qdata.get("original_samples", target_sig.samples)
            intervals = qdata.get("interval_indices", [])
            encoded = qdata.get("encoded_values", [])
            quantized = qdata.get("quantized_values", target_sig.samples)
            errors = qdata.get("error_values", [])

            for row, n in enumerate(target_sig.indices):
                item_idx = QTableWidgetItem(str(int(n)))
                item_idx.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.table_details.setItem(row, 0, item_idx)

                x_val = orig_samples[row] if row < len(orig_samples) else 0.0
                item_orig = QTableWidgetItem(f"{x_val:.3f}")
                item_orig.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
                self.table_details.setItem(row, 1, item_orig)

                iv_val = intervals[row] if row < len(intervals) else ""
                item_iv = QTableWidgetItem(str(iv_val))
                item_iv.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.table_details.setItem(row, 2, item_iv)

                code_val = encoded[row] if row < len(encoded) else ""
                item_code = QTableWidgetItem(str(code_val))
                item_code.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                font = item_code.font()
                font.setFamily("Consolas, Courier New, monospace")
                item_code.setFont(font)
                self.table_details.setItem(row, 3, item_code)

                q_val = quantized[row] if row < len(quantized) else 0.0
                item_q = QTableWidgetItem(f"{q_val:.3f}")
                item_q.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
                item_q.setForeground(QColor("#16a34a"))
                self.table_details.setItem(row, 4, item_q)

                e_val = errors[row] if row < len(errors) else 0.0
                item_err = QTableWidgetItem(f"{e_val:.3f}")
                item_err.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
                item_err.setForeground(QColor("#d97706"))
                self.table_details.setItem(row, 5, item_err)
        else:
            headers = ["Index (n)", f"Value ({target_sig.alias})"]
            self.table_details.setColumnCount(2)
            self.table_details.setHorizontalHeaderLabels(headers)
            self.table_details.setRowCount(target_sig.n_samples)

            is_result = (self.result_signal is not None and target_sig is self.result_signal)
            for row, (n, val) in enumerate(zip(target_sig.indices, target_sig.samples)):
                item_idx = QTableWidgetItem(str(int(n)))
                item_idx.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.table_details.setItem(row, 0, item_idx)

                item_val = QTableWidgetItem(f"{val:.2f}")
                item_val.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
                if is_result:
                    item_val.setForeground(QColor("#16a34a"))
                self.table_details.setItem(row, 1, item_val)

    def _on_apply_operation_clicked(self):
        algo: DSPAlgorithm = self.combo_op.currentData()
        if not algo:
            return

        self.procedural_steps = []

        try:
            params = self._get_dynamic_param_values()
            sources: List[Signal] = []

            if algo.category == "classification":
                target_sig = self._get_active_signal()
                if not target_sig:
                    QMessageBox.warning(self, "No Target Signal", "Please select the signal to classify.")
                    return
                class_a = QFileDialog.getExistingDirectory(self, "Select Class A folder")
                if not class_a:
                    return
                class_b = QFileDialog.getExistingDirectory(self, "Select Class B folder")
                if not class_b:
                    return
                label, score_a, score_b = algo.run_func(target_sig, class_a, class_b)
                message = f"{target_sig.name}: {label}\nClass A average maximum: {score_a:.6f}\nClass B average maximum: {score_b:.6f}"
                self.lbl_status_badge.setText(message)
                QMessageBox.information(self, "Classification Result", message)
                return

            if algo.category in ("conversion", "quantization"):
                target_sig = self._get_active_signal()
                if not target_sig:
                    QMessageBox.warning(self, "No Target Signal", "Please click a signal to select it.")
                    return
                mode = "bits" if self.radio_quant_bits.isChecked() else "levels"
                num_bits = self.spin_quant_bits.value()
                num_levels = self.spin_quant_levels.value()

                alias_prefix = target_sig.alias or "X"
                base_name = f"{alias_prefix}_Quantized"
                existing = {s.name for s in self.signals}
                sig_name = base_name
                c = 2
                while sig_name in existing:
                    sig_name = f"{base_name} ({c})"
                    c += 1

                quantized_sig = algo.run_func(
                    target_sig,
                    mode=mode,
                    num_bits=num_bits,
                    num_levels=num_levels,
                    new_name=sig_name,
                    new_alias=f"{alias_prefix}_Q"
                )
                if target_sig.fs:
                    quantized_sig.fs = target_sig.fs

                self.signals.append(quantized_sig)
                self.active_signal_name = quantized_sig.name
                self.current_operation_name = f"Quantization on {target_sig.name}"
                qdata = quantized_sig.quantization_data
                self.lbl_status_badge.setText(
                    f"Created '{quantized_sig.name}': L={qdata['num_levels']}, B={qdata['num_bits']} bits."
                )
                self._rebuild_signals_ui()
                self._update_views()
                return

            elif algo.category == "single_signal":
                # Used by Moving Average (window size param) and
                # First / Second Derivative (sharpening).
                target_sig = self._get_active_signal()
                if not target_sig:
                    QMessageBox.warning(self, "No Target Signal", "Please click a signal to select it.")
                    return
                self.result_signal = algo.run_func(target_sig, **params)
                sources = [target_sig]
                self.current_operation_name = f"{algo.name} on {target_sig.name}"

            elif algo.category == "multi_signals":
                addition_signals = []
                for i in range(self.list_addition_signals.count()):
                    item = self.list_addition_signals.item(i)
                    sig = item.data(Qt.ItemDataRole.UserRole)
                    if sig:
                        addition_signals.append(sig)

                if not addition_signals:
                    QMessageBox.warning(self, "No Signals in List", "Please add at least one signal to the addition list.")
                    return
                self.result_signal = algo.run_func(addition_signals, **params)
                sources = addition_signals
                self.current_operation_name = f"{algo.name} on {len(addition_signals)} signals"

            elif algo.category == "two_signals":
                # Used by Convolution (First Signal A * Second Signal B).
                sig_a = self.combo_sig_a.currentData()
                sig_b = self.combo_sig_b.currentData()
                if not sig_a or not sig_b:
                    QMessageBox.warning(self, "Missing Signals", "Two signals are required.")
                    return
                self.result_signal = algo.run_func(sig_a, sig_b, **params)
                sources = [sig_a, sig_b]
                self.current_operation_name = f"{algo.name}: {sig_a.name} and {sig_b.name}"

            # Keep the time axis: the result inherits fs only when every source
            # signal has the same sampling frequency.
            if (self.result_signal is not None and sources
                    and all(s.fs for s in sources)
                    and len({s.fs for s in sources}) == 1
                    and algo.name not in ("FIR Filtering", "Direct Correlation", "Auto Correlation", "Time Delay")):
                self.result_signal.fs = sources[0].fs

            self.show_result = True
            self._rebuild_signals_ui()

            # Select the result so the Signal Details table shows the answers.
            if self.result_signal is not None:
                self._set_active_signal(self.result_signal.name)
                self.lbl_status_badge.setText(
                    f"{algo.name} done: '{self.result_signal.name}' has "
                    f"{self.result_signal.n_samples} samples "
                    f"(starts at n={int(self.result_signal.indices[0])})."
                )
            self._update_views()
            if algo.name == "Time Delay":
                result = self.result_signal
                self.lbl_status_badge.setText(f"Peak lag: {result.peak_index}; delay: {result.delay_samples} samples ({result.delay_seconds:.9g} s)")
            elif algo.name == "FIR Filtering":
                result = self.result_signal
                coeff = result.filter_coefficients
                message = f"{coeff.window.title()} window | N={coeff.n_samples}"
                self.lbl_status_badge.setText(message + " | Save coefficients using the button.")

        except Exception as e:
            QMessageBox.critical(self, "Operation Error", str(e))
            self.lbl_status_badge.setText(f"Error: {e}")

    def _on_fourier_dft_clicked(self):
        signal = self.combo_fourier_signal.currentData()
        if signal is None:
            QMessageBox.warning(self, "No Input Signal", "Load or generate a signal first.")
            return
        try:
            sampling_frequency = self.spin_fourier_fs.value()
            self.fourier_spectrum = compute_dft(
                signal, sampling_frequency
            )
            signal.fs = self.fourier_spectrum.sampling_frequency
            self._update_views()
            self.fourier_canvas.plot_spectrum(self.fourier_spectrum)
            self.lbl_fourier_status.setText(
                f"DFT computed for '{signal.name}' "
                f"({signal.n_samples} samples, "
                f"{self.fourier_spectrum.sampling_frequency:g} Hz)."
            )
        except Exception as exc:
            QMessageBox.critical(self, "DFT Error", str(exc))
            self.lbl_fourier_status.setText(f"DFT error: {exc}")

    def _on_fourier_signal_changed(self, index):
        signal = self.combo_fourier_signal.currentData()
        if signal is not None and signal.fs:
            self.spin_fourier_fs.setValue(signal.fs)

    def _on_fourier_load_spectrum_clicked(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Open Amplitude/Phase Spectrum",
            "",
            "Text Files (*.txt);;All Files (*)"
        )
        if not file_path:
            return
        try:
            self.fourier_spectrum = read_amplitude_phase_file(
                file_path, self.spin_fourier_fs.value()
            )
            self.fourier_canvas.plot_spectrum(self.fourier_spectrum)
            self.lbl_fourier_status.setText(
                f"Loaded {self.fourier_spectrum.coefficients.size} "
                f"amplitude/phase pairs from '{os.path.basename(file_path)}'."
            )
        except Exception as exc:
            QMessageBox.critical(self, "Spectrum Load Error", str(exc))
            self.lbl_fourier_status.setText(f"Spectrum load error: {exc}")

    def _on_fourier_idft_clicked(self):
        if self.fourier_spectrum is None:
            QMessageBox.warning(
                self, "No Fourier Spectrum",
                "Compute a DFT or load an amplitude/phase file first."
            )
            return
        try:
            base_name = "IDFT Reconstructed"
            existing_names = {signal.name for signal in self.signals}
            result_name = base_name
            suffix = 2
            while result_name in existing_names:
                result_name = f"{base_name} ({suffix})"
                suffix += 1
            self.result_signal = compute_idft(
                self.fourier_spectrum, name=result_name
            )
            self.show_result = True
            self.active_signal_name = self.result_signal.name
            self.current_operation_name = "IDFT reconstruction"
            self.procedural_steps = [
                f"Reconstructed {self.result_signal.n_samples} samples by IDFT."
            ]
            self._rebuild_signals_ui()
            self._update_views()
            self.lbl_fourier_status.setText(
                f"Reconstructed '{self.result_signal.name}' "
                f"({self.result_signal.n_samples} samples)."
            )
            self.tabs.setCurrentIndex(0)
        except Exception as exc:
            QMessageBox.critical(self, "IDFT Error", str(exc))
            self.lbl_fourier_status.setText(f"IDFT error: {exc}")

    def _on_load_signal_clicked(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Open Signal File", "", "Text Files (*.txt);;All Files (*)"
        )
        if not file_path:
            return

        try:
            letters = ['X', 'Y', 'Z', 'W', 'A', 'B', 'C', 'D']
            next_idx = len(self.signals)
            default_alias = letters[next_idx] if next_idx < len(letters) else f"S{next_idx + 1}"
            base_name = os.path.splitext(os.path.basename(file_path))[0]
            existing = {s.name for s in self.signals}
            sig_name, counter = base_name, 2
            while sig_name in existing:
                sig_name = f"{base_name} ({counter})"
                counter += 1

            try:
                sig = read_signal_from_file(file_path, default_name=sig_name, default_alias=default_alias)
            except ValueError:
                sig = read_template(file_path)
                sig.name = sig_name
                sig.alias = default_alias
            self.signals.append(sig)
            self.active_signal_name = sig.name

            self._rebuild_signals_ui()
            self._update_views()
            self.lbl_status_badge.setText(f"Loaded '{sig.name}' ({sig.n_samples} samples).")

        except Exception as e:
            QMessageBox.critical(self, "File Load Error", f"Could not load signal file:\n{str(e)}")

    def _on_generate_signal(self, kind):
        dlg = GenerateSignalDialog(kind, self)
        if dlg.exec() != QDialog.DialogCode.Accepted:
            return
        k, A, theta, f, fs, dur = dlg.values()
        try:
            letters = ['X', 'Y', 'Z', 'W', 'A', 'B', 'C', 'D']
            idx = len(self.signals)
            alias = letters[idx] if idx < len(letters) else f"S{idx + 1}"
            base = "Sine" if k == "sin" else "Cosine"
            existing = {s.name for s in self.signals}
            name, c = base, 2
            while name in existing:
                name = f"{base} {c}"
                c += 1

            sig = generate_signal(k, A, theta, f, fs, dur, name=name, alias=alias)
            self.signals.append(sig)
            self.active_signal_name = sig.name
            self._rebuild_signals_ui()
            self._update_views()
            self.lbl_status_badge.setText(f"Generated '{sig.name}' ({sig.n_samples} samples).")
        except Exception as e:
            QMessageBox.critical(self, "Generation Error", str(e))
    def _on_remove_signal_clicked(self):
        target = self._get_active_signal()

        # If the selected item is the result, Remove clears the result.
        if target is not None and target is self.result_signal:
            self._on_clear_result_clicked()
            return

        if not self.signals:
            return

        # Compare by identity, not equality.
        if target is None or not any(s is target for s in self.signals):
            target = self.signals[-1]

        self.signals = [s for s in self.signals if s is not target]
        self.lbl_status_badge.setText(f"Removed signal '{target.name}'.")
        self.active_signal_name = self.signals[0].name if self.signals else None
        self._rebuild_signals_ui()
        self._update_views()

    def _on_save_coefficients_clicked(self):
        if self.result_signal is None or not hasattr(self.result_signal, "filter_coefficients"):
            return
        path, _ = QFileDialog.getSaveFileName(self, "Save FIR Coefficients", "filter_coefficients.txt", "Text Files (*.txt);;All Files (*)")
        if path:
            try:
                write_signal_to_file(self.result_signal.filter_coefficients, path)
                self.lbl_status_badge.setText(f"Coefficients saved to {os.path.basename(path)}.")
            except Exception as e:
                QMessageBox.critical(self, "Save Error", str(e))

    def _on_save_result_clicked(self):
        if self.result_signal is None:
            QMessageBox.warning(self, "No Result", "No result signal to save.")
            return

        file_path, _ = QFileDialog.getSaveFileName(
            self, "Save Result Signal", "result_signal.txt", "Text Files (*.txt);;All Files (*)"
        )
        if not file_path:
            return

        try:
            write_signal_to_file(self.result_signal, file_path)
            self.lbl_status_badge.setText(f"Result saved to {os.path.basename(file_path)}.")
            QMessageBox.information(self, "Saved", f"Result signal saved successfully to:\n{file_path}")
        except Exception as e:
            QMessageBox.critical(self, "Save Error", f"Could not save file:\n{str(e)}")

    def _on_clear_result_clicked(self):
        if self.result_signal is not None and self.active_signal_name == self.result_signal.name:
            self.active_signal_name = self.signals[0].name if self.signals else None
        self.result_signal = None
        self.current_operation_name = "None"
        self.procedural_steps = []
        self._rebuild_signals_ui()
        self._update_views()
        self.lbl_status_badge.setText("Result cleared.")

    def _load_initial_signals(self):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        task_dir = os.path.join(base_dir, "tasks", "Lab 1", "Task 1 testcases and testing functions")
        s1 = find_file_ci(task_dir, "Signal1.txt")
        s2 = find_file_ci(task_dir, "Signal2.txt")
        if s1 and s2:
            self.signals = [
                read_signal_from_file(s1, default_name="Signal 1", default_alias="X"),
                read_signal_from_file(s2, default_name="Signal 2", default_alias="Y")
            ]
        self.result_signal = None
        self._rebuild_signals_ui()
        self._update_views()

    def _toggle_stems(self):
        self.canvas.show_stems = self.btn_stems.isChecked()
        self.btn_stems.setText("Stems: ON" if self.canvas.show_stems else "Stems: OFF")
        self._update_views()

    def _toggle_lines(self):
        self.canvas.show_lines = self.btn_lines.isChecked()
        self.btn_lines.setText("Lines: ON" if self.canvas.show_lines else "Lines: OFF")
        self._update_views()

    def _toggle_grid(self):
        self.canvas.show_grid = self.btn_grid.isChecked()
        self.btn_grid.setText("Grid: ON" if self.canvas.show_grid else "Grid: OFF")
        self._update_views()


def run_app():
    app = QApplication.instance() or QApplication(sys.argv)
    app.setStyleSheet(QSS_STYLE)
    win = DSPMainWindow()
    win.show()
    return app.exec()