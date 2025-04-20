from PyQt5.QtWidgets import QLayout, QSizePolicy, QWidgetItem
from PyQt5.QtCore import QRect, QSize, Qt
import math

class FlowLayout(QLayout):
    def __init__(self, parent=None, margin=0, spacing=10):
        super().__init__(parent)
        self.setContentsMargins(margin, margin, margin, margin)
        self.setSpacing(spacing)
        self.item_list = []

    def addItem(self, item):
        self.item_list.append(item)

    def count(self):
        return len(self.item_list)

    def itemAt(self, index):
        return self.item_list[index] if 0 <= index < len(self.item_list) else None

    def takeAt(self, index):
        return self.item_list.pop(index) if 0 <= index < len(self.item_list) else None

    def expandingDirections(self):
        return Qt.Orientations(Qt.Orientation(0))

    def hasHeightForWidth(self):
        return True

    def heightForWidth(self, width):
        return self.doLayout(QRect(0, 0, width, 0), test_only=True).height()

    def sizeHint(self):
        return self.minimumSize()

    def minimumSize(self):
        size = self.doLayout(QRect(0, 0, 0, 0), test_only=True)
        return size

    def setGeometry(self, rect):
        super().setGeometry(rect)
        self.doLayout(rect, test_only=False)

    def doLayout(self, rect, test_only):
        x, y = rect.x(), rect.y()
        spacing = self.spacing()
        content_width = rect.width() - self.contentsMargins().left() - self.contentsMargins().right()

        # Find the maximum number of items per row
        dummy_item_width = 300  # reference size (or compute from sizeHint)
        max_items_per_row = max(1, (content_width + spacing) // (dummy_item_width + spacing))

        if max_items_per_row == 0:
            return QSize(0, 0)

        # Compute actual item width based on spacing and content width
        total_spacing = (max_items_per_row - 1) * spacing
        item_width = (content_width - total_spacing) // max_items_per_row

        row_height = 0
        total_height = 0
        current_row_items = 0
        item_top = y
        item_left = x + self.contentsMargins().left()

        for i, item in enumerate(self.item_list):
            item_size_hint = item.sizeHint()
            item_height = item_size_hint.height()

            if current_row_items == max_items_per_row:
                item_left = x + self.contentsMargins().left()
                item_top += row_height + spacing
                total_height += row_height + spacing
                row_height = 0
                current_row_items = 0

            if not test_only:
                item.setGeometry(QRect(int(item_left), int(item_top), int(item_width), int(item_height)))

            item_left += item_width + spacing
            row_height = max(row_height, item_height)
            current_row_items += 1

        total_height += row_height
        margins = self.contentsMargins()
        total_height += margins.top() + margins.bottom()

        return QSize(content_width, total_height)
