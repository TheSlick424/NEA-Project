import tkinter as tk
from pygame.display import message_box
from tkinter import messagebox
import math
from Dictionaries import node_dict, THE_path, node_dict_copy

class ManualGraphSidebar(tk.Frame):
    def __init__(self, parent, canvas_frame):
        super().__init__(parent, bg="red4")

        self.canvas = canvas_frame
        self.parent = parent

        self.rowconfigure(0, weight=2)
        self.rowconfigure(1, weight=1)
        self.rowconfigure(2, weight=1)
        self.rowconfigure(3, weight=1)
        self.rowconfigure(4, weight=3)
        self.rowconfigure(5, weight=1)
        self.columnconfigure(0, weight=1)
        self.columnconfigure(1, weight=1)
        self.grid_propagate(False)

        self.label = tk.Label(self, text="Generate Manual Graph", font=("Helvetica", 20), bg="red4", fg="white")
        self.label.grid(row=0, column=0, columnspan=2, sticky="nsew")

        self.add_node_button = tk.Button(self, text="Add Node", font=("Helvetica", 20), bg="DarkGreen",
                                         command=self.add_node)
        self.add_node_button.grid(row=1, column=0)

        self.remove_node_button = tk.Button(self, text="Remove Node", font=("Helvetica", 20), bg="DarkRed",
                                            command=self.remove_node)
        self.remove_node_button.grid(row=1, column=1)

        self.add_edge_button = tk.Button(self, text="Add/Edit Edge", font=("Helvetica", 20), bg="DarkGreen",
                                         command=self.add_edge)
        self.add_edge_button.grid(row=2, column=0)

        self.remove_edge_button = tk.Button(self, text="Remove Edge", font=("Helvetica", 20), bg="DarkRed",
                                            command=self.remove_edge)
        self.remove_edge_button.grid(row=2, column=1)

        self.set_start_node_button = tk.Button(self, text="Set Start Node", font=("Helvetica", 20), bg="gold2",
                                               command=self.set_start_node)
        self.set_start_node_button.grid(row=3, column=0)

        self.set_end_node_button = tk.Button(self, text="Set End Node", font=("Helvetica", 20), bg="orange3",
                                             command=self.set_end_node)
        self.set_end_node_button.grid(row=3, column=1)

        self.listbox = tk.Listbox(self, font=("Helvetica", 20), selectmode="multiple")
        self.listbox.grid(row=4, column=0, columnspan=2, sticky="nsew",
                          padx=50)

        self.run_algorithm_button = tk.Button(self, text="Finalise Setup", font=("Helvetica", 20), bg="purple4",
                                              command=self.finalise_setup)
        self.run_algorithm_button.grid(row=5, column=0, columnspan=2)

    def add_node(self):
        self.label['text'] = "Click To Add Node"
        self.parent.bind("<Button-1>", self.add_single_node)
        self.adding_node = AddNode(self)
        self.adding_node.grid(row= 0, column= 0, rowspan= 4, columnspan= 2, sticky= "nsew")

    def add_single_node(self, event):
        if event.x_root <= self.canvas.winfo_width() and event.y_root <= self.canvas.winfo_height():
            self.canvas.add_node(event)
            self.parent.unbind("<Button-1>")
            self.adding_node.destroy()
            self.listbox.insert("end", f"Node {self.canvas.node_count}")
            self.label['text'] = "Generate Manual Graph"

    def add_edge(self):
        self.edge = AddEdgeFrame(self, self.canvas)
        self.edge.grid(row=1, column=0, rowspan=3, columnspan=2, sticky="nsew")
        self.label['text'] = "Enter Node Numbers"

    def remove_node(self):
        self.removing_node = RemoveNodeFrame(self, self.canvas)
        self.removing_node.grid(row=1, column=0, rowspan=3, columnspan=2, sticky="nsew")
        self.label["text"] ='''Select 1 Node In List 
Or Enter Node Number'''

    def remove_edge(self):
        self.removing_edge = RemoveEdgeFrame(self, self.canvas)
        self.removing_edge.grid(row=1, column=0, rowspan=3, columnspan=2, sticky="nsew")
        self.label["text"] = "Select 2 Nodes To Remove Edge"

    def set_start_node(self):
        self.setting_start_node = SetStartNodeFrame(self, self.canvas)
        self.setting_start_node.grid(row=1, column=0, rowspan=3, columnspan=2, sticky="nsew")
        self.label["text"] = "Select 1 Node To Set As Start"

    def set_end_node(self):
        self.setting_end_node = SetEndNodeFrame(self, self.canvas)
        self.setting_end_node.grid(row=1, column=0, rowspan=3, columnspan=2, sticky="nsew")
        self.label["text"] = "Select 1 Node To Set As End"

    def finalise_setup(self):
        shortest_path = []
        explanations = []
        visuals = []
        start = None
        goal = None
        step_count = 0
        iteration_count = 1

        for node in node_dict_copy:
            THE_path[node] = {"Path Distance": float("inf"),
                              "Heuristic": node_dict[node]["Heuristic"],
                              "Combined Distance": float("inf"),
                              "Previous Node": None}
            if node_dict_copy[node]["Start"]:
                start = node
            elif node_dict_copy[node]["End"]:
                goal = node

        step_count += 1

        THE_path[start]["Combined Distance"] = 0
        THE_path[start]["Path Distance"] = 0

        explanations.append(f"{step_count}) Set the combined distance of {start} to 0.\n")
        visuals.append(None)

        while node_dict_copy:
            explanations.append(f"Iteration {iteration_count}:\n")
            visuals.append(None)

            shortest = None
            step_count += 1
            for node in node_dict_copy:
                if shortest is None:
                    shortest = node
                elif THE_path[node]["Combined Distance"] < THE_path[shortest]["Combined Distance"]:
                    shortest = node

            explanations.append(f"{step_count}) Found the node with current shortest distance to be {shortest}.\n")
            visuals.append(["New shortest node", shortest])

            if node_dict[shortest]["End"]:
                break

            for neighbour, path_cost in node_dict_copy[shortest]["Neighbours"].items():
                if neighbour == THE_path[shortest]["Previous Node"] or node_dict[neighbour]["Checked"]:
                    continue

                step_count += 1
                explanations.append(f"{step_count}) Checking path between {shortest} and {neighbour}.\n")
                visuals.append(["Checking path", shortest, neighbour])

                if neighbour in node_dict_copy and THE_path[shortest]["Path Distance"] + \
                        node_dict_copy[shortest]["Neighbours"][
                            neighbour] < \
                        THE_path[neighbour]["Path Distance"]:
                    step_count += 1
                    explanations.append(f"{step_count}) Found that the path between {shortest} and {neighbour} is quicker than what we originally had for {neighbour}.\n")
                    visuals.append(None)

                    THE_path[neighbour]["Path Distance"] = THE_path[shortest]["Path Distance"] + \
                                                           node_dict_copy[shortest]["Neighbours"][neighbour]
                    THE_path[neighbour]["Combined Distance"] = THE_path[neighbour]["Path Distance"] + \
                                                               THE_path[neighbour]["Heuristic"]
                    THE_path[neighbour]["Previous Node"] = shortest

                    step_count += 1
                    explanations.append(
                        f'''{step_count}) Changed the path distance of {neighbour} to {THE_path[shortest]["Path Distance"] + node_dict_copy[shortest]["Neighbours"][neighbour]}.\n''')
                    visuals.append(None)
                    step_count += 1
                    explanations.append(
                        f'''{step_count}) Change the combined distance of {neighbour} to {THE_path[neighbour]["Path Distance"] + THE_path[neighbour]["Heuristic"]}.\n''')
                    visuals.append(None)
                    step_count += 1
                    explanations.append(f'''{step_count}) Set the previous node for {neighbour} to {shortest}.\n''')
                    visuals.append(None)
                step_count += 1
                explanations.append(f"{step_count}) Finished checking the path between {shortest} and {neighbour}.\n")
                visuals.append(["Checked path", shortest, neighbour])

            node_dict_copy.pop(shortest)
            step_count += 1
            explanations.append(f"{step_count}) Finished checking all paths for {shortest}.\n")
            visuals.append(["Checked shortest node", shortest])
            node_dict[shortest]["Checked"] = True
            iteration_count += 1

        step_count += 1
        explanations.append(
            f"{step_count}) {goal} has the shortest distance. This means we can now work backwards to find the shortest path.\n")
        visuals.append(None)

        current_node = goal
        while current_node is not start:
            shortest_path.insert(0, current_node)
            current_node = THE_path[current_node]["Previous Node"]

        shortest_path.insert(0, start)

        explanations.append("The shortest path is:\n")
        visuals.append(None)
        for i in range(len(shortest_path) - 1):
            explanations.append(f"{shortest_path[i]} -> ")

            if i == 0:
                visuals.append(["Final path start", shortest_path[i]])
            else:
                visuals.append(["Final path", shortest_path[i], shortest_path[i - 1]])
        explanations.append(f"{shortest_path[len(shortest_path) - 1]}")
        visuals.append(["Final path", shortest_path[len(shortest_path) - 1], shortest_path[len(shortest_path) - 2]])

        self.finalising_setup = AStarAlgorithmFrame(self, self.canvas, explanations, visuals)
        self.finalising_setup.grid(row=0, column=0, rowspan=6, columnspan=2, sticky="nsew")

class AddNode(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg= "red4")

        self.label = tk.Label(self, text= "Click Anywhere On Canvas",
                              font= ("Helvetica", 20), bg= "red4", fg= "white")
        self.label.place(relx= 0.5, rely= 0.3, anchor= "center")

        self.cancel = tk.Button(self, text= "Cancel", font= ("Helvetica", 20), bg= "red4", command= self.destroy)
        self.cancel.place(relx= 0.5, rely= 0.6, anchor= "center")

class AddEdgeFrame(tk.Frame):
    def __init__(self, parent, canvas_frame):
        super().__init__(parent, bg="red4")

        self.canvas = canvas_frame

        self.rowconfigure(0, weight=1)
        self.rowconfigure(1, weight=1)
        self.rowconfigure(2, weight=1)
        self.rowconfigure(3, weight=1)
        self.columnconfigure(0, weight=1)
        self.columnconfigure(1, weight=1)
        self.grid_propagate(False)

        self.label_node1 = tk.Label(self, text="Node 1:", font=("Helvetica", 20), bg="red4")
        self.label_node1.grid(row=0, column=0)

        self.label_node2 = tk.Label(self, text="Node 2:", font=("Helvetica", 20), bg="red4")
        self.label_node2.grid(row=1, column=0)

        self.label_weight = tk.Label(self, text="Weight:", font=("Helvetica", 20), bg="red4")
        self.label_weight.grid(row=2, column=0)

        self.entry_node1 = tk.Entry(self, font=("Helvetica", 20))
        self.entry_node1.grid(row=0, column=1)

        self.entry_node2 = tk.Entry(self, font=("Helvetica", 20))
        self.entry_node2.grid(row=1, column=1)

        self.entry_weight = tk.Entry(self, font=("Helvetica", 20))
        self.entry_weight.grid(row=2, column=1)

        self.frame = tk.Frame(self, bg= "red4")
        self.frame.grid(row= 3, column=0, columnspan= 2, sticky= "nsew")
        self.frame.columnconfigure(0, weight= 1)
        self.frame.columnconfigure(1, weight= 1)
        self.frame.rowconfigure(0, weight= 1)

        self.add_edge_button = tk.Button(self.frame, text="Add/Edit Edge", font=("Helvetica", 20), bg="DarkGreen",
                                         command=self.add_edge)
        self.add_edge_button.grid(row= 0, column= 0)

        self.cancel_button = tk.Button(self.frame, text= "Cancel", font= ("Helvetica", 20), bg= "red4",
                                       command= self.destroy)
        self.cancel_button.grid(row= 0, column= 1)

        self.label = parent.label

    def add_edge(self):
        integers = True
        empty = False

        if len(self.entry_node1.get()) > 0 and len(self.entry_node2.get()) > 0 and len(self.entry_weight.get()) > 0:
            for char in self.entry_node1.get():
                if char not in "0123456789":
                    integers = False
            for char in self.entry_node2.get():
                if char not in "0123456789":
                    integers = False
            for char in self.entry_weight.get():
                if char not in "0123456789.":
                    integers = False
        else:
            empty = True

        if not empty:
            if integers:
                node1 = f"Node {int(self.entry_node1.get())}"
                node2 = f"Node {int(self.entry_node2.get())}"
                if node1 in node_dict.keys() and node2 in node_dict.keys() and node1 != node2 and float(self.entry_weight.get()) > 0\
                        and node1 not in node_dict[node2]["Neighbours"].keys() and node2 not in node_dict[node1]["Neighbours"].keys():
                    self.canvas.add_edge(int(self.entry_node1.get()),
                                         int(self.entry_node2.get()),
                                         float(self.entry_weight.get()))
                    self.label["text"] = "Generate Manual Graph"
                    self.destroy()
                elif node1 not in node_dict.keys():
                    message_box("Error", f"{node1} does not exist", "error")
                elif node2 not in node_dict.keys():
                    message_box("Error", f"{node2} does not exist", "error")
                elif float(self.entry_weight.get()) <= 0:
                    message_box("Error", "Weight must be greater than 0", "error")
                elif node1 == node2:
                    message_box("Error", "Enter 2 Different Nodes", "error")
                elif node1 in node_dict[node2]["Neighbours"].keys():
                    edit_edge = messagebox.askyesno("Edit Edge", "Do you want to change the weight of the edge?")
                    if edit_edge:
                        self.canvas.add_edge(int(self.entry_node1.get()),
                                             int(self.entry_node2.get()),
                                             float(self.entry_weight.get()))
            else:
                message_box("Error", "Only Enter Integers (Except Weight)", "error")
        else:
            message_box("Error", "Enter Numbers", "error")

class RemoveNodeFrame(tk.Frame):
    def __init__(self, parent, canvas_frame):
        super().__init__(parent, bg="red4")

        self.canvas = canvas_frame

        self.rowconfigure(0, weight= 1)
        self.rowconfigure(1, weight= 1)
        self.columnconfigure(0, weight= 1)
        self.columnconfigure(1, weight= 1)
        self.grid_propagate(False)

        self.button = tk.Button(self, text="Remove Node", font=("Helvetica", 20), bg="red4",
                                command=self.remove_node)
        self.button.grid(row= 1, column= 0)

        self.cancel = tk.Button(self, text= "Cancel", font= ("Helvetica", 20), bg= "red4",
                                command= self.destroy)
        self.cancel.grid(row= 1, column= 1)

        self.entry = tk.Entry(self, font= ("Helvetica", 20))
        self.entry.grid(row= 0, column= 0, columnspan= 2)

        self.listbox = parent.listbox
        self.label = parent.label

    def remove_node(self):
        entry = self.entry.get()

        if len(self.listbox.curselection()) == 1 and entry == "":
            self.canvas.remove_node(self.listbox.get(self.listbox.curselection()))
            self.listbox.delete(self.listbox.curselection())
            self.label["text"] = "Generate Manual Graph"
            self.listbox.selection_clear(0, tk.END)
            self.destroy()
        elif len(self.listbox.curselection()) != 1 and entry == "":
            message_box("Error", "Select 1 Node To Remove", "error")
        elif entry != "" and len(self.listbox.curselection()) == 0 and f"Node {entry}" in node_dict.keys():
            self.canvas.remove_node(f"Node {entry}")
            for i in range(self.listbox.size()):
                if self.listbox.get(i) == f"Node {entry}":
                    self.listbox.delete(i)
            self.label["text"] = "Generate Manual Graph"
            self.listbox.selection_clear(0, tk.END)
            self.destroy()
        elif entry != "" and len(self.listbox.curselection()) == 0 and f"Node {entry}" not in node_dict.keys():
            message_box("Error", f"Node {entry} does not exist", "error")
        elif entry != "" and len(self.listbox.curselection()) != 0 and f"Node {entry}" in node_dict.keys():
            message_box("Error", "Either Enter Number In Entry OR Select From Listbox", "error")

class RemoveEdgeFrame(tk.Frame):
    def __init__(self, parent, canvas_frame):
        super().__init__(parent, bg="red4")

        self.canvas = canvas_frame

        self.rowconfigure(0, weight= 1)
        self.columnconfigure(0, weight= 1)
        self.columnconfigure(1, weight= 1)

        self.button = tk.Button(self, text="Remove Edge", font=("Helvetica", 20), bg="red4",
                                command=self.remove_edge)
        self.button.grid(row= 0, column=0)

        self.cancel = tk.Button(self, text= "Cancel", font= ("Helvetica", 20), bg= "red4",
                                command= self.destroy)
        self.cancel.grid(row= 0, column= 1)

        self.listbox = parent.listbox
        self.label = parent.label

    def remove_edge(self):
        arr = []
        for value in self.listbox.curselection():
            arr.append(self.listbox.get(value))

        if len(arr) == 2 and arr[0] in node_dict[arr[1]]["Neighbours"].keys():
            self.canvas.remove_edge(arr)
            self.label["text"] = "Generate Manual Graph"
            self.listbox.selection_clear(0, tk.END)
            self.destroy()
        elif len(arr) != 2:
            message_box("Error", "Select 2 Nodes", "error")
        elif arr[0] not in node_dict[arr[1]]["Neighbours"].keys():
            message_box("Error", f"{arr[0]} And {arr[1]} Are Not Connected", "error")

class SetStartNodeFrame(tk.Frame):
    def __init__(self, parent, canvas_frame):
        super().__init__(parent, bg="red4")

        self.canvas = canvas_frame

        self.rowconfigure(0, weight= 1)
        self.columnconfigure(0, weight= 1)
        self.columnconfigure(1, weight= 1)

        self.set_start_node_button = tk.Button(self, text="Set Start Node", font=("Helvetica", 20), bg="gold2",
                                               command=self.set_start_node)
        self.set_start_node_button.grid(row= 0, column= 0)

        self.cancel = tk.Button(self, text= "Cancel", font= ("Helvetica", 20), bg= "red4",
                                command= self.destroy)
        self.cancel.grid(row= 0, column= 1)

        self.listbox = parent.listbox
        self.label = parent.label

    def set_start_node(self):
        start_exists = False
        for key in node_dict:
            if node_dict[key]["Start"]:
                start_exists = True

        if len(self.listbox.curselection()) == 1:
            if not start_exists:
                self.canvas.set_start_node(self.listbox.get(self.listbox.curselection()))
                self.label["text"] = "Generate Manual Graph"
                self.listbox.selection_clear(0, tk.END)
                self.destroy()
            else:
                change_start = messagebox.askyesno("Change Start Node", "Do You Want To Change Start Node?")
                if change_start:
                    self.canvas.set_start_node(self.listbox.get(self.listbox.curselection()))
                    self.label["text"] = "Generate Manual Graph"
                    self.listbox.selection_clear(0, tk.END)
                    self.destroy()
        elif len(self.listbox.curselection()) != 1:
            message_box("Error", "Select 1 Node", "error")

class SetEndNodeFrame(tk.Frame):
    def __init__(self, parent, canvas_frame):
        super().__init__(parent, bg="red4")

        self.canvas = canvas_frame

        self.rowconfigure(0, weight= 1)
        self.columnconfigure(0, weight= 1)
        self.columnconfigure(1, weight= 1)

        self.set_end_node_button = tk.Button(self, text="Set End Node", font=("Helvetica", 20), bg="orange3",
                                             command=self.set_end_node)
        self.set_end_node_button.grid(row= 0, column= 0)

        self.cancel = tk.Button(self, text= "Cancel", font= ("Helvetica", 20), bg= "red4",
                                command= self.destroy)
        self.cancel.grid(row= 0, column= 1)

        self.listbox = parent.listbox
        self.label = parent.label

    def set_end_node(self):
        end_exists = False
        for key in node_dict:
            if node_dict[key]["End"]:
                end_exists = True

        if len(self.listbox.curselection()) == 1:
            if not end_exists:
                self.canvas.set_end_node(self.listbox.get(self.listbox.curselection()))
                self.label["text"] = "Generate Manual Graph"
                self.listbox.selection_clear(0, tk.END)
                self.destroy()
            else:
                change_end = messagebox.askyesno("Change End Node", "Do You Want To Change End Node?")
                if change_end:
                    self.canvas.set_end_node(self.listbox.get(self.listbox.curselection()))
                    self.label["text"] = "Generate Manual Graph"
                    self.listbox.selection_clear(0, tk.END)
                    self.destroy()
        elif len(self.listbox.curselection()) != 1:
            message_box("Error", "Select 1 Node", "error")

class AStarAlgorithmFrame(tk.Frame):
    def __init__(self, parent, canvas_frame, explanations, visuals):
        super().__init__(parent, bg="red4")

        self.canvas = canvas_frame

        self.rowconfigure(0, weight=5)
        self.rowconfigure(1, weight=1)
        self.rowconfigure(2, weight=1)
        self.columnconfigure(0, weight=1)
        self.columnconfigure(1, weight=1)
        self.grid_propagate(False)

        self.explanations = explanations
        self.visuals = visuals

        self.textbox = tk.Text(self, wrap=tk.WORD, font=("Helvetica", 15))
        self.textbox.grid(row=0, column=0, columnspan=2, sticky="nsew")

        self.label = tk.Label(self, text="Speed:", font=("Helvetica", 20), bg="red4", fg="white")
        self.label.grid(row=1, column=0, sticky="nsew")

        self.speed_slider = tk.Scale(self, from_=1, to=100, orient="horizontal", length=150)
        self.speed_slider.grid(row=1, column=1)

        self.next_step_button = tk.Button(self, text="Next Step", bg="red4", font=("Helvetica", 20),
                                          command= self.run_visuals_man)
        self.next_step_button.grid(row=2, column=0)
        self.next_step_index = 0

        self.run_algorithm_button = tk.Button(self, text="Run Algorithm Auto", font=("Helvetica", 20), bg="purple4",
                                              command= self.run_visuals_auto)
        self.run_algorithm_button.grid(row=2, column=1)

    def run_visuals_man(self):
        self.run_visuals_manual(self.explanations, self.visuals, self.next_step_index)

    def run_visuals_manual(self, explanations, visuals, index):
        if index < len(explanations):
            if explanations[index] is not None:
                self.textbox.insert(tk.END, explanations[index])
                self.textbox.see(tk.END)

            if visuals[index] is not None:
                if visuals[index][0] == "New shortest node":
                    self.canvas.new_shortest_node_visual(visuals[index][1])
                elif visuals[index][0] == "Checking path":
                    self.canvas.checking_path_visual(visuals[index][1], visuals[index][2])
                elif visuals[index][0] == "Checked shortest node":
                    self.canvas.checked_shortest_node_visual(visuals[index][1])
                elif visuals[index][0] == "Checked path":
                    self.canvas.checked_path_visual(visuals[index][1], visuals[index][2])
                elif visuals[index][0] == "Final path start":
                    self.canvas.final_path_start_visual(visuals[index][1])
                elif visuals[index][0] == "Final path":
                    self.canvas.final_path_visual(visuals[index][1], visuals[index][2])
            self.next_step_index += 1

    def run_visuals_auto(self):
        speed = self.speed_slider.get()
        self.run_visuals_automatic(self.explanations, self.visuals, self.next_step_index, speed)

    def run_visuals_automatic(self, explanations, visuals, index, speed):
        speed = self.speed_slider.get()
        if index < len(explanations):
            if explanations[index] is not None:
                self.textbox.insert(tk.END, explanations[index])
                self.textbox.see(tk.END)

            if visuals[index] is not None:
                if visuals[index][0] == "New shortest node":
                    self.canvas.new_shortest_node_visual(visuals[index][1])
                elif visuals[index][0] == "Checking path":
                    self.canvas.checking_path_visual(visuals[index][1], visuals[index][2])
                elif visuals[index][0] == "Checked shortest node":
                    self.canvas.checked_shortest_node_visual(visuals[index][1])
                elif visuals[index][0] == "Checked path":
                    self.canvas.checked_path_visual(visuals[index][1], visuals[index][2])
                elif visuals[index][0] == "Final path start":
                    self.canvas.final_path_start_visual(visuals[index][1])
                elif visuals[index][0] == "Final path":
                    self.canvas.final_path_visual(visuals[index][1], visuals[index][2])

            self.next_step_index += 1
            self.after(math.floor(101 / speed), lambda: self.run_visuals_automatic(explanations, visuals, self.next_step_index, speed))