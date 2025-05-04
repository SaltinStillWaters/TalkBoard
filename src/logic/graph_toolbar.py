from matplotlib.backends.backend_qt5agg import NavigationToolbar2QT as NavigationToolbar

class GraphToolbar(NavigationToolbar):
    toolitems = [
        ('Home', 'Reset original view', 'home', 'home'),
        ('Pan', 'Pan axes with left mouse, zoom with right', 'move', 'pan'),
        ('Zoom', 'Zoom to rectangle', 'zoom_to_rect', 'zoom'),
    ]