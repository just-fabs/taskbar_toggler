import ctypes
import win32con
import win32gui

def toggle_taskbar():
    taskbar = win32gui.FindWindow("Shell_TrayWnd", None)
    if taskbar:
        is_visible = win32gui.IsWindowVisible(taskbar)
        if is_visible:
            # Hide the taskbar
            win32gui.ShowWindow(taskbar, win32con.SW_HIDE)
        else:
            # Show the taskbar
            win32gui.ShowWindow(taskbar, win32con.SW_SHOW)
            # Set the taskbar to be always on top
            win32gui.SetWindowPos(
                taskbar, win32con.HWND_TOPMOST, 0, 0, 0, 0,
                win32con.SWP_NOMOVE | win32con.SWP_NOSIZE
            )

if __name__ == "__main__":
    toggle_taskbar()  # Toggle the taskbar's visibility