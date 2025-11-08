"""
To-Do List Application using Tkinter
A simple and interactive task management application
"""

import tkinter as tk
from tkinter import messagebox, font
import json
import os

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("📝 My To-Do List")
        self.root.geometry("500x600")
        self.root.resizable(False, False)
        
        # Set color scheme
        self.bg_color = "#f0f0f0"
        self.primary_color = "#4CAF50"
        self.secondary_color = "#2196F3"
        self.danger_color = "#f44336"
        
        self.root.configure(bg=self.bg_color)
        
        # Data file for persistence
        self.data_file = "tasks.json"
        self.tasks = self.load_tasks()
        
        # Create UI
        self.create_widgets()
        self.load_tasks_to_listbox()
        
    def create_widgets(self):
        """Create all UI widgets"""
        
        # Title Label
        title_font = font.Font(family="Helvetica", size=20, weight="bold")
        title_label = tk.Label(
            self.root,
            text="✨ My To-Do List ✨",
            font=title_font,
            bg=self.bg_color,
            fg="#333"
        )
        title_label.pack(pady=20)
        
        # Frame for input
        input_frame = tk.Frame(self.root, bg=self.bg_color)
        input_frame.pack(pady=10, padx=20, fill=tk.X)
        
        # Entry widget for new tasks
        self.task_entry = tk.Entry(
            input_frame,
            font=("Helvetica", 12),
            width=30,
            relief=tk.FLAT,
            bg="white",
            fg="#333"
        )
        self.task_entry.pack(side=tk.LEFT, padx=(0, 10), ipady=8)
        self.task_entry.bind('<Return>', lambda e: self.add_task())
        self.task_entry.focus()
        
        # Add button
        add_btn = tk.Button(
            input_frame,
            text="➕ Add Task",
            command=self.add_task,
            bg=self.primary_color,
            fg="white",
            font=("Helvetica", 10, "bold"),
            relief=tk.FLAT,
            cursor="hand2",
            padx=15,
            pady=8
        )
        add_btn.pack(side=tk.LEFT)
        
        # Frame for listbox and scrollbar
        list_frame = tk.Frame(self.root, bg=self.bg_color)
        list_frame.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
        
        # Scrollbar
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Listbox for tasks
        self.task_listbox = tk.Listbox(
            list_frame,
            font=("Helvetica", 11),
            selectmode=tk.SINGLE,
            bg="white",
            fg="#333",
            selectbackground=self.secondary_color,
            selectforeground="white",
            relief=tk.FLAT,
            yscrollcommand=scrollbar.set,
            height=15
        )
        self.task_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.task_listbox.yview)
        
        # Frame for action buttons
        button_frame = tk.Frame(self.root, bg=self.bg_color)
        button_frame.pack(pady=10, padx=20)
        
        # Complete button
        complete_btn = tk.Button(
            button_frame,
            text="✓ Mark Complete",
            command=self.mark_complete,
            bg=self.secondary_color,
            fg="white",
            font=("Helvetica", 10, "bold"),
            relief=tk.FLAT,
            cursor="hand2",
            padx=15,
            pady=8
        )
        complete_btn.grid(row=0, column=0, padx=5)
        
        # Delete button
        delete_btn = tk.Button(
            button_frame,
            text="🗑 Delete Task",
            command=self.delete_task,
            bg=self.danger_color,
            fg="white",
            font=("Helvetica", 10, "bold"),
            relief=tk.FLAT,
            cursor="hand2",
            padx=15,
            pady=8
        )
        delete_btn.grid(row=0, column=1, padx=5)
        
        # Clear all button
        clear_btn = tk.Button(
            button_frame,
            text="🧹 Clear All",
            command=self.clear_all,
            bg="#FF9800",
            fg="white",
            font=("Helvetica", 10, "bold"),
            relief=tk.FLAT,
            cursor="hand2",
            padx=15,
            pady=8
        )
        clear_btn.grid(row=0, column=2, padx=5)
        
        # Task counter
        self.counter_label = tk.Label(
            self.root,
            text="Total Tasks: 0",
            font=("Helvetica", 10),
            bg=self.bg_color,
            fg="#666"
        )
        self.counter_label.pack(pady=10)
        
    def add_task(self):
        """Add a new task to the list"""
        task = self.task_entry.get().strip()
        
        if task:
            task_data = {
                "text": task,
                "completed": False
            }
            self.tasks.append(task_data)
            self.update_listbox()
            self.task_entry.delete(0, tk.END)
            self.save_tasks()
        else:
            messagebox.showwarning("Warning", "Please enter a task!")
            
    def mark_complete(self):
        """Mark selected task as complete"""
        try:
            index = self.task_listbox.curselection()[0]
            self.tasks[index]["completed"] = not self.tasks[index]["completed"]
            self.update_listbox()
            self.save_tasks()
        except IndexError:
            messagebox.showwarning("Warning", "Please select a task!")
            
    def delete_task(self):
        """Delete selected task"""
        try:
            index = self.task_listbox.curselection()[0]
            task_text = self.tasks[index]["text"]
            
            if messagebox.askyesno("Confirm Delete", f"Delete task: '{task_text}'?"):
                del self.tasks[index]
                self.update_listbox()
                self.save_tasks()
        except IndexError:
            messagebox.showwarning("Warning", "Please select a task!")
            
    def clear_all(self):
        """Clear all tasks"""
        if self.tasks:
            if messagebox.askyesno("Confirm Clear", "Delete all tasks?"):
                self.tasks = []
                self.update_listbox()
                self.save_tasks()
        else:
            messagebox.showinfo("Info", "No tasks to clear!")
            
    def update_listbox(self):
        """Update the listbox display"""
        self.task_listbox.delete(0, tk.END)
        
        for task in self.tasks:
            display_text = task["text"]
            if task["completed"]:
                display_text = f"✓ {display_text}"
            else:
                display_text = f"○ {display_text}"
            
            self.task_listbox.insert(tk.END, display_text)
            
            # Change color for completed tasks
            if task["completed"]:
                self.task_listbox.itemconfig(tk.END, fg="#999")
        
        # Update counter
        completed = sum(1 for task in self.tasks if task["completed"])
        total = len(self.tasks)
        self.counter_label.config(
            text=f"Total Tasks: {total} | Completed: {completed} | Pending: {total - completed}"
        )
        
    def load_tasks_to_listbox(self):
        """Load tasks from data into listbox"""
        self.update_listbox()
        
    def save_tasks(self):
        """Save tasks to JSON file"""
        try:
            with open(self.data_file, 'w') as f:
                json.dump(self.tasks, f, indent=2)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save tasks: {str(e)}")
            
    def load_tasks(self):
        """Load tasks from JSON file"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    return json.load(f)
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load tasks: {str(e)}")
                return []
        return []


def main():
    """Main function to run the application"""
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
