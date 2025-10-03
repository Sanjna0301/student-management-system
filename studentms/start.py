import tkinter as tk
from tspanle import TeacherPanelApp   
from stpanle import StudentPanel      

class MainApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Main Panel")
        self.root.geometry("600x400")
        self.root.configure(bg="white")

        tk.Label(root, text="Welcome to Management System", font=("Arial", 20, "bold"), bg="white").pack(pady=40)

        tk.Button(root, text="Teacher Panel", font=("Arial", 14), bg="#6B6B6C", fg="white", width=20, height=2,
                  command=self.open_teacher_panel).pack(pady=20)

        tk.Button(root, text="Student Panel", font=("Arial", 14), bg="#6B6B6C", fg="white", width=20, height=2,
                  command=self.open_student_panel).pack(pady=20)

    def open_teacher_panel(self):
        teacher_window = tk.Toplevel(self.root)
        TeacherPanelApp(teacher_window)

    def open_student_panel(self):
        student_window = tk.Toplevel(self.root)
        StudentPanel(student_window)

# Run Main App
if __name__ == "__main__":
    root = tk.Tk()
    app = MainApp(root)
    root.mainloop()

