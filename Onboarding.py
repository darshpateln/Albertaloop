import argparse
from enum import Enum
from datetime import datetime
import tkinter as tk


class PodState(Enum):
    '''
    creates new enumeration named PodState
    Each line define a unique state of the pod.
    '''
    FAULT = "FAULT"
    SAFE_TO_APPROACH = "SAFE TO APPROACH"
    READY_TO_LAUNCH = "READY TO LAUNCH"
    CRAWL = "CRAWL"



def log_transition(command, prev_state, new_state):
    '''
    Prints a timestamped log message showing what command was received, the previous state and new state after provessing.
    '''
    timestamp =  datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    if prev_state == new_state:
        print(f"{timestamp} - Command '{command}' executed. State reamins {new_state.value}.")
    else: 
        print(f"{timestamp} - Transitioning from {prev_state.value} -> {new_state.value} (Command: {command})")




def handle_command(command, state):
    '''
    Given a commnd and state returns a new state according to the transition rules.
    '''       
    prev_state = state
    if state == PodState.FAULT:
        print("System is in FAULT - must restart the program to recover")
        return state 
    if state == PodState.SAFE_TO_APPROACH:
        if command == "request_launch":
            state = PodState.READY_TO_LAUNCH
        elif command == "trigger fault":
            state = PodState.FAULT
    elif state == PodState.READY_TO_LAUNCH:
        if command == "request_crawl":
            state = PodState.CRAWL
        elif command == "trigger_fault":
            state == PodState.FAULT
    elif state == PodState.CRAWL:
        if command == "trigger_fault":
            state = PodState.FAULT
    log_transition(command, prev_state, state)
    return state



def run_cli():
    '''
    runs the FSM in text based terminal mode.

    '''
    state = PodState.SAFE_TO_APPROACH
    print(f"Pod starting in state: {state.value} ")
    while True: #infinie loop unit user input exit
        command = input("\nEnter command (request_launch, request_crawl, trigger_fault,exit): ").strip().lower()
        if command == "exit":
            print("exiting the program, GOOODBYEE!")
            break
        new_state = handle_command(command, state)
        state = new_state
        print(f"current state: {state.value}")


class PodFSMApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Pod FSM Simulator")
        self.state = PodState.SAFE_TO_APPROACH
        self.label = tk.Label(root, text = f"state: {self.state.value}", font = ("Times New Roman", 16), width = 30)
        self.label.pack(pady=20)
        self.log_box = tk.Text(root, height = 10, width = 60, state = "disabled")
        self.log_box.pack(pady=10)
        for text, cmd in [
            ("Request Launch", "request_launch"),
            ("Request Crawl", "request_crawl"),
            ("Trigger Fault", "request_fault"),
            ("Exit", "exit"),
        ]:
            tk.Button(root, text=text, command=lambda c=cmd: self.handle_command(c), width=20).pack(pady=2)
        self.update_color()

    def update_color(self):
        colors = {
            PodState.FAULT: "#d10909",
            PodState.SAFE_TO_APPROACH: "#0bf30b",
            PodState.READY_TO_LAUNCH: "#09b5ee",
            PodState.CRAWL: "#dede0a",
        }
        self.label.config(text=f"state: {self.state.value}", bg=colors[self.state])

    def log(self, message):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.log_box.config(state="normal")
        self.log_box.insert(tk.END, f"{timestamp} - {message}\n")
        self.log_box.config(state="disabled")
        self.log_box.see(tk.END)

    def handle_command(self, command):
        if command == "exit":
            self.root.quit()
            return
        prev_state = self.state
        new_state = handle_command(command, self.state)
        self.state = new_state
        if prev_state == new_state:
            self.log(f"Command '{command}' executed. state reamins {self.state.value}.")
        else:
            self.log(f"Transitioning from {prev_state.value} -> {self.state.value} (Command: {command})")
        self.update_color()


def run_gui():
    root = tk.Tk()
    app = PodFSMApp(root)
    root.mainloop()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Pod FSM simulator")
    parser.add_argument("--gui", action="store_true", help = "Run with GUI visulization")
    args = parser.parse_args()

    if args.gui:
        run_gui()
    else:
        run_cli()






