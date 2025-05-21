from PyQt5.QtWidgets import QLayout
from PyQt5.QtCore import QRect, QSize, Qt

class FlowLayout(QLayout):
    """
    A custom layout that arranges child widgets in a flowing manner, wrapping them into rows
    as necessary based on the available width, similar to text flow or flexbox.
    """

    def __init__(self, parent=None, margin=0, spacing=10):
        """
        Initializes the FlowLayout.

        Args:
            parent (QWidget): The parent widget, optional.
            margin (int): Margin size around the layout.
            spacing (int): Space between widgets.
        """

        super().__init__(parent)
        self.setContentsMargins(margin, margin, margin, margin)
        self.setSpacing(spacing)
        self.item_list = []

    def addItem(self, item):
        """
        Adds a new QLayoutItem to the layout.

        Args:
            item (QLayoutItem): The item to add.
        """

        self.item_list.append(item)

    def count(self):
        """
        Returns the number of items managed by this layout.

        Returns:
            int: Number of items.
        """

        return len(self.item_list)

    def itemAt(self, index):
        """
        Returns the item at a given index.

        Args:
            index (int): Index of the item.

        Returns:
            QLayoutItem or None: The item at index or None if out of range.
        """

        return self.item_list[index] if 0 <= index < len(self.item_list) else None

    def takeAt(self, index):
        """
        Removes and returns the item at the given index.

        Args:
            index (int): Index of the item to remove.

        Returns:
            QLayoutItem or None: The removed item or None if index invalid.
        """

        return self.item_list.pop(index) if 0 <= index < len(self.item_list) else None

    def expandingDirections(self):
        """
        Specifies the directions in which this layout can expand.

        Returns:
            Qt.Orientations: No expansion in any direction.
        """

        return Qt.Orientations(Qt.Orientation(0))

    def hasHeightForWidth(self):
        """
        Indicates this layout’s height depends on its width.

        Returns:
            bool: True because height depends on width.
        """

        return True

    def heightForWidth(self, width):
        """
        Calculates the preferred height for a given width.

        Args:
            width (int): The available width.

        Returns:
            int: The calculated height.
        """

        return self.doLayout(QRect(0, 0, width, 0), test_only=True).height()

    def sizeHint(self):
        """
        Returns the preferred size of the layout.

        Returns:
            QSize: Preferred size.
        """

        return self.minimumSize()

    def minimumSize(self):
        """
        Returns the minimum size of the layout.

        Returns:
            QSize: Minimum size required.
        """

        return self.doLayout(QRect(0, 0, 0, 0), test_only=True)

    def setGeometry(self, rect):
        """
        Sets the geometry of the layout within the given rectangle.

        Args:
            rect (QRect): The rectangle to layout within.
        """

        super().setGeometry(rect)
        self.doLayout(rect, test_only=False)

    def doLayout(self, rect, test_only):
        """
        Positions the items inside the given rectangle and calculates total layout size.

        Args:
            rect (QRect): The rectangle available for layout.
            test_only (bool): If True, only calculates size without setting geometry.

        Returns:
            QSize: The total size occupied by the layout.
        """

        x, y = rect.x(), rect.y()
        spacing = self.spacing()
        content_width = rect.width() - self.contentsMargins().left() - self.contentsMargins().right()

        # Estimate max items per row using a dummy width (could be refined)
        dummy_item_width = 300  # Reference width per item (could be improved by dynamic sizing)
        max_items_per_row = max(1, (content_width + spacing) // (dummy_item_width + spacing))

        if max_items_per_row == 0:
            return QSize(0, 0)

        # Calculate actual width per item based on available space and spacing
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

            # Move to next row if current row is full
            if current_row_items == max_items_per_row:
                item_left = x + self.contentsMargins().left()
                item_top += row_height + spacing
                total_height += row_height + spacing
                row_height = 0
                current_row_items = 0

            # Position the item if not in test mode
            if not test_only:
                item.setGeometry(QRect(int(item_left), int(item_top), int(item_width), int(item_height)))

            item_left += item_width + spacing
            row_height = max(row_height, item_height)
            current_row_items += 1

        total_height += row_height
        margins = self.contentsMargins()
        total_height += margins.top() + margins.bottom()

        # Return total size including margins
        return QSize(content_width, total_height)