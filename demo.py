import ctypes
import win32con
import win32gui

def unhide_taskbar():
    taskbar = win32gui.FindWindow("Shell_TrayWnd", None)
    if taskbar:
        # Show the taskbar window
        win32gui.ShowWindow(taskbar, win32con.SW_SHOW)
        # Remove the auto-hide style
        ex_style = win32gui.GetWindowLong(taskbar, win32con.GWL_EXSTYLE)
        win32gui.SetWindowLong(taskbar, win32con.GWL_EXSTYLE, ex_style & ~win32con.WS_EX_TOPMOST)
        # Set the taskbar to be always on top
        win32gui.SetWindowPos(
            taskbar, win32con.HWND_TOPMOST, 0, 0, 0, 0,
            win32con.SWP_NOMOVE | win32con.SWP_NOSIZE
        )

if __name__ == "__main__":
    unhide_taskbar() #check if the taskbar is hidden and unhide it