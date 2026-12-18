import tkinter as tk
from random import randint, choice
import math
from Dictionaries import node_dict, node_dict_copy

class CanvasFrame(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        self.parent = parent

        self.canvas = tk.Canvas(self, bg = "black")
        self.canvas.pack(fill= "both", expand = True)

        self.node_count = 0
        self.node_size = 0

    def add_node(self, event):
        self.node_size = 50

        xcoord1 = event.x - (self.node_size / 2)
        ycoord1 = event.y - (self.node_size / 2)
        xcoord2 = event.x + (self.node_size / 2)
        ycoord2 = event.y + (self.node_size / 2)

        self.node_count += 1
        self.canvas.create_oval(xcoord1, ycoord1, xcoord2, ycoord2, fill = "red", outline = "red", tags= (f"Node {self.node_count}",))
        self.canvas.create_text((xcoord1 + xcoord2) // 2, (ycoord1 + ycoord2) // 2, text= self.node_count,
                                font= ("Helvetica", 20), tags= (f"Node {self.node_count} text",))

        node_dict[f"Node {self.node_count}"] = {"x": (xcoord1 + xcoord2) // 2,
                                      "y": (ycoord1 + ycoord2) // 2,
                                      "Start": False,
                                      "End": False,
                                      "Heuristic": None,
                                      "Neighbours": {},
                                      "Checked": False}

        node_dict_copy[f"Node {self.node_count}"] = {"x": (xcoord1 + xcoord2) // 2,
                                      "y": (ycoord1 + ycoord2) // 2,
                                      "Start": False,
                                      "End": False,
                                      "Heuristic": None,
                                      "Neighbours": {},
                                      "Checked": False}

    def remove_node(self, node):
        self.canvas.delete(node)
        self.canvas.delete(f"{node} text")

        for key in node_dict[node]["Neighbours"]:
            self.canvas.delete(f"{node} {key}")
            self.canvas.delete(f"{node} {key} text")

            del node_dict[key]["Neighbours"][node]
            del node_dict_copy[key]["Neighbours"][node]

        node_dict.pop(node)
        node_dict_copy.pop(node)

    def add_edge(self, node1, node2, weight):
        if f"Node {node1}" not in node_dict[f"Node {node2}"]["Neighbours"].keys():
            size = 10

            xcoord1 = node_dict[f"Node {node1}"]["x"]
            ycoord1 = node_dict[f"Node {node1}"]["y"]
            xcoord2 = node_dict[f"Node {node2}"]["x"]
            ycoord2 = node_dict[f"Node {node2}"]["y"]

            text_x = (xcoord1 + xcoord2) / 2
            text_y = (ycoord1 + ycoord2) / 2

            self.canvas.create_line(xcoord1, ycoord1, xcoord2, ycoord2, fill = "brown4", width = size, tags= (f"Node {node1} Node {node2}", f"Node {node2} Node {node1}"))
            self.canvas.create_text(text_x, text_y, text= weight, font= ("Helvetica", 20), fill= "white", tags= (f"Node {node1} Node {node2} text", f"Node {node2} Node {node1} text"))

            if node_dict[f"Node {node1}"]["Start"]:
                self.canvas.create_oval(xcoord1 - 25, ycoord1 - 25, xcoord1 + 25, ycoord1 + 25, fill = "Dark Green",
                                        outline= "DarkGreen", tags= (f"Node {node1}",))
                self.canvas.create_text(xcoord1, ycoord1, text=node1,
                                        font=("Helvetica", 20), tags= (f"Node {node1} text",))
            elif node_dict[f"Node {node1}"]["End"]:
                self.canvas.create_oval(xcoord1 - 25, ycoord1 - 25, xcoord1 + 25, ycoord1 + 25, fill="Black",
                                        outline="Black", tags= (f"Node {node1}",))
                self.canvas.create_text(xcoord1, ycoord1, text=node1, fill= "white",
                                        font=("Helvetica", 20), tags= (f"Node {node1} text",))
            else:
                self.canvas.create_oval(xcoord1 - 25, ycoord1 - 25, xcoord1 + 25, ycoord1 + 25, fill= "red", outline= "red",
                                        tags= (f"Node {node1}",))
                self.canvas.create_text(xcoord1, ycoord1, text=node1,
                                        font=("Helvetica", 20), tags= (f"Node {node1} text",))

            if node_dict[f"Node {node2}"]["Start"]:
                self.canvas.create_oval(xcoord2 - 25, ycoord2 - 25, xcoord2 + 25, ycoord2 + 25, fill = "Dark Green",
                                        outline= "DarkGreen", tags= (f"Node {node2}",))
                self.canvas.create_text(xcoord2, ycoord2, text=node2,
                                        font=("Helvetica", 20), tags= (f"Node {node2} text",))
            elif node_dict[f"Node {node2}"]["End"]:
                self.canvas.create_oval(xcoord2 - 25, ycoord2 - 25, xcoord2 + 25, ycoord2 + 25, fill="Black",
                                        outline="Black", tags= (f"Node {node2}",))
                self.canvas.create_text(xcoord2, ycoord2, text=node2, fill= "white",
                                        font=("Helvetica", 20), tags= (f"Node {node2} text",))
            else:
                self.canvas.create_oval(xcoord2 - 25, ycoord2 - 25, xcoord2 + 25, ycoord2 + 25, fill="red",
                                        outline="red", tags= (f"Node {node2}",))
                self.canvas.create_text(xcoord2, ycoord2, text=node2,
                                        font=("Helvetica", 20), tags= (f"Node {node2} text", ))

        else:
            self.canvas.itemconfig(f"Node {node1} Node {node2} text", text= weight)

        node_dict[f"Node {node1}"]["Neighbours"][f"Node {node2}"] = weight
        node_dict[f"Node {node2}"]["Neighbours"][f"Node {node1}"] = weight
        node_dict_copy[f"Node {node1}"]["Neighbours"][f"Node {node2}"] = weight
        node_dict_copy[f"Node {node2}"]["Neighbours"][f"Node {node1}"] = weight

    def remove_edge(self, nodes):
        node1 = nodes[0]
        node2 = nodes[1]

        self.canvas.delete(f"{node1} {node2}")
        self.canvas.delete(f"{node1} {node2} text")

        del node_dict[node1]["Neighbours"][node2]
        del node_dict[node2]["Neighbours"][node1]
        del node_dict_copy[node1]["Neighbours"][node2]
        del node_dict_copy[node2]["Neighbours"][node1]

    def set_start_node(self, node):
        for key in node_dict:
            if node_dict[key]["Start"]:
                self.canvas.itemconfig(key, fill= "red", outline= "red")
                node_dict[key]["Start"] = False
                node_dict_copy[key]["Start"] = False

        self.canvas.itemconfig(node, fill="DarkGreen", outline= "DarkGreen")

        node_dict[node]["Start"] = True
        node_dict_copy[node]["Start"] = True

    def set_end_node(self, node):
        for key in node_dict:
            if node_dict[key]["End"]:
                self.canvas.itemconfig(key, fill= "red", outline= "red")
                self.canvas.itemconfig(f"{key} text", fill= "black")
                node_dict[key]["End"] = False
                node_dict_copy[key]["End"] = False

        self.canvas.itemconfig(node, fill= "purple4", outline= "purple4")
        self.canvas.itemconfig(f"{node} text", fill= "white")

        node_dict[node]["End"] = True
        node_dict_copy[node]["End"] = True

        for key in node_dict:
            node_dict[key]["Heuristic"] = math.ceil(math.sqrt(((node_dict[key]["x"] - node_dict[node]["x"])**2) + (node_dict[key]["y"] - node_dict[node]["y"]) **2))
            node_dict_copy[key]["Heuristic"] = math.ceil(math.sqrt(((node_dict_copy[key]["x"] - node_dict_copy[node]["x"]) ** 2) + (
                        node_dict_copy[key]["y"] - node_dict_copy[node]["y"]) ** 2))

    def new_shortest_node_visual(self, node):
        self.canvas.itemconfig(node, fill= "gold", outline= "gold")
        self.canvas.itemconfig(f"{node} text", fill= "black")

    def checked_shortest_node_visual(self, node):
        self.canvas.itemconfig(node, fill= "gray50", outline= "gray50")
        self.canvas.itemconfig(f"{node} text", fill= "black")

    def checking_path_visual(self, node1, node2):
        self.canvas.itemconfig(f"{node1} {node2}", fill= "gold", width= self.node_size / 5)
        self.canvas.itemconfig(node1, fill= "gold", outline= "gold")

    def checked_path_visual(self, node1, node2):
        self.canvas.itemconfig(f"{node1} {node2}", fill= "gray50")
        self.canvas.itemconfig(node1, fill= "gold", outline= "gold")
        self.canvas.itemconfig(node2, fill= "red", outline= "red")

    def final_path_start_visual(self, node):
        self.canvas.itemconfig(node, fill= "forest green", outline= "forest green")

    def final_path_visual(self, node1, node2):
        self.canvas.itemconfig(f"{node1} {node2}", fill= "forest green")
        self.canvas.itemconfig(node1, fill= "forest green", outline= "forest green")
        self.canvas.itemconfig(node2, fill= "forest green", outline= "forest green")

    def generate_random_graph(self, nodes):
        node_dict.clear()
        node_dict_copy.clear()
        self.canvas.delete("all")

        canvas_width = self.canvas.winfo_width()
        canvas_height = self.canvas.winfo_height()

        cols = math.ceil(math.sqrt(nodes * canvas_width / canvas_height))
        rows = math.ceil(nodes / cols)

        nodes_per_row = nodes // rows
        extra_nodes = nodes % rows
        row_nodes = [nodes_per_row for _ in range(rows)]

        for row in range(rows):
            if extra_nodes == 0:
                break
            else:
                if row < extra_nodes:
                    row_nodes[row] += 1


        node_count = 1
        for row in range(rows):
            x_spacing = canvas_width / row_nodes[row]
            y_spacing = canvas_height / rows
            self.node_size = y_spacing / 1.5
            if self.node_size > 100:
                self.node_size = 100

            for node in range(row_nodes[row]):
                x_coord = (node + 0.2) * x_spacing + randint(-math.floor(x_spacing * 0.1), math.floor(x_spacing * 0.1))
                y_coord = y_spacing * (row + 0.2) + randint(-math.floor(y_spacing * 0.1), math.floor(y_spacing * 0.1))

                if node_count == 1:
                    node_dict[f"Node {node_count}"] = {"x": x_coord + self.node_size / 2,
                                                       "y": y_coord + self.node_size / 2,
                                                       "row": row,
                                                       "column": node,
                                                       "Start": True,
                                                       "End": False,
                                                       "Heuristic": 0,
                                                       "Neighbours": {},
                                                       "Checked": False}
                    node_dict_copy[f"Node {node_count}"] = {"x": x_coord + self.node_size / 2,
                                                       "y": y_coord + self.node_size / 2,
                                                       "row": row,
                                                       "column": node,
                                                       "Start": True,
                                                       "End": False,
                                                       "Heuristic": 0,
                                                       "Neighbours": {},
                                                       "Checked": False}
                elif node_count == nodes:
                    node_dict[f"Node {node_count}"] = {"x": x_coord + self.node_size / 2,
                                                       "y": y_coord + self.node_size / 2,
                                                       "row": row,
                                                       "column": node,
                                                       "Start": False,
                                                       "End": True,
                                                       "Heuristic": 0,
                                                       "Neighbours": {},
                                                       "Checked": False}
                    node_dict_copy[f"Node {node_count}"] = {"x": x_coord + self.node_size / 2,
                                                       "y": y_coord + self.node_size / 2,
                                                       "row": row,
                                                       "column": node,
                                                       "Start": False,
                                                       "End": True,
                                                       "Heuristic": 0,
                                                       "Neighbours": {},
                                                       "Checked": False}
                else:
                    node_dict[f"Node {node_count}"] = {"x": x_coord + self.node_size / 2,
                                                       "y": y_coord + self.node_size / 2,
                                                       "row": row,
                                                       "column": node,
                                                       "Start": False,
                                                       "End": False,
                                                       "Heuristic": 0,
                                                       "Neighbours": {},
                                                       "Checked": False}
                    node_dict_copy[f"Node {node_count}"] = {"x": x_coord + self.node_size / 2,
                                                       "y": y_coord + self.node_size / 2,
                                                       "row": row,
                                                       "column": node,
                                                       "Start": False,
                                                       "End": False,
                                                       "Heuristic": 0,
                                                       "Neighbours": {},
                                                       "Checked": False}
                node_count += 1

        for node in node_dict:
            if node[5:] != nodes:
                node_dict[node]["Heuristic"] = math.ceil(math.sqrt((node_dict[f"Node {nodes}"]["x"] - node_dict[node]["x"])**2 +
                                                                   (node_dict[f"Node {nodes}"]["y"] - node_dict[node]["y"])**2))

        for node in node_dict:
            if nodes <= 10:
                edges = randint(1, 2)
            elif 11 < nodes < 300:
                edges = randint(1, 5)
            else:
                edges = randint(1, 7)

            close_nodes = [int(node[5:]) - 1, int(node[5:]) + 1, int(node[5:]) + cols, int(node[5:]) - cols,
                           int(node[5:]) + cols - 1, int(node[5:]) + cols + 1, int(node[5:]) - cols - 1,
                           int(node[5:]) - cols + 1, int(node[5:]) + cols - 2, int(node[5:]) + cols + 2]

            colour = self.calculate_colour(node_dict[node]["Heuristic"])

            for i in range(edges + 1):
                connected_node = choice(close_nodes)
                while int(connected_node) < 1 or int(connected_node) > nodes or connected_node in node_dict[node]["Neighbours"] \
                        or (node_dict[node]["row"] == node_dict[f"Node {connected_node}"]["row"] and max(int(node[5:]),
                                                                                                         int(connected_node)) - min(int(node[5:]), int(connected_node)) != 1)\
                        or (max(int(node_dict[node]["row"]), int(node_dict[f"Node {connected_node}"]["row"])) - min(int(node_dict[node]["row"]),
                                                                                                                    int(node_dict[f"Node {connected_node}"]["row"])) > 1)\
                        or (max(int(node_dict[node]["column"]), int(node_dict[f"Node {connected_node}"]["column"])) - min(int(node_dict[node]["column"]),
                                                                                                                          int(node_dict[f"Node {connected_node}"]["column"])) > 1):
                    connected_node = choice(close_nodes)

                weight = math.ceil(math.sqrt((node_dict[node]["x"] - node_dict[f"Node {connected_node}"]["x"])**2 +
                                   (node_dict[node]["y"] - node_dict[f"Node {connected_node}"]["y"])**2))

                node_dict[node]["Neighbours"][f"Node {connected_node}"] = weight
                node_dict_copy[node]["Neighbours"][f"Node {connected_node}"] = weight
                node_dict[f"Node {connected_node}"]["Neighbours"][node] = weight
                node_dict_copy[f"Node {connected_node}"]["Neighbours"][node] = weight

                x_coord1 = node_dict[node]["x"]
                y_coord1 = node_dict[node]["y"]
                x_coord2 = node_dict[f"Node {connected_node}"]["x"]
                y_coord2 = node_dict[f"Node {connected_node}"]["y"]

                self.canvas.create_line(x_coord1, y_coord1, x_coord2, y_coord2, fill= "gray50", width = self.node_size / 20, tags= (f"{node} Node {connected_node}", f"Node {connected_node} {node}",))

                if node_dict[node]["Start"]:
                    self.canvas.create_oval(x_coord1 - self.node_size / 2, y_coord1 - self.node_size / 2, x_coord1 + self.node_size / 2, y_coord1 + self.node_size / 2,
                                            fill="DarkGreen", outline="green", tags= (f"{node}",))
                    self.canvas.create_text(x_coord1, y_coord1, text=node[5:], font=("Helvetica", math.floor(self.node_size / 2.5)),
                                            fill="black", tags= (f"{node} text",))
                elif node_dict[node]["End"]:
                    self.canvas.create_oval(x_coord1 - self.node_size / 2, y_coord1 - self.node_size / 2, x_coord1 + self.node_size / 2, y_coord1 + self.node_size / 2,
                                            fill="purple4", outline="purple4", tags= (f"{node}",))
                    self.canvas.create_text(x_coord1, y_coord1, text=node[5:], font=("Helvetica", math.floor(self.node_size / 2.5)),
                                            fill="white", tags= (f"{node} text",))
                else:
                    self.canvas.create_oval(x_coord1 - self.node_size / 2, y_coord1 - self.node_size / 2, x_coord1 + self.node_size / 2, y_coord1 + self.node_size / 2,
                                            fill=colour, outline=colour, tags= (f"{node}",))
                    self.canvas.create_text(x_coord1, y_coord1, text=node[5:], font=("Helvetica", math.floor(self.node_size / 2.5)),
                                            fill="black", tags= (f"{node} text",))

                if node_dict[f"Node {connected_node}"]["Start"]:
                    self.canvas.create_oval(x_coord2 - self.node_size / 2, y_coord2 - self.node_size / 2, x_coord2 + self.node_size / 2, y_coord2 + self.node_size / 2,
                                            fill="DarkGreen", outline="green", tags= (f"Node {connected_node}",))
                    self.canvas.create_text(x_coord2, y_coord2, text=connected_node, font=("Helvetica", math.floor(self.node_size / 2.5)),
                                            fill="black", tags= (f"Node {connected_node} text",))
                elif node_dict[f"Node {connected_node}"]["End"]:
                    self.canvas.create_oval(x_coord2 - self.node_size / 2, y_coord2 - self.node_size / 2, x_coord2 + self.node_size / 2, y_coord2 + self.node_size / 2,
                                            fill="purple4", outline="purple4", tags= (f"Node {connected_node}",))
                    self.canvas.create_text(x_coord2, y_coord2, text=connected_node, font=("Helvetica", math.floor(self.node_size / 2.5)),
                                            fill="white", tags= (f"Node {connected_node} text",))
                else:
                    self.canvas.create_oval(x_coord2 - self.node_size / 2, y_coord2 - self.node_size / 2, x_coord2 + self.node_size / 2, y_coord2 + self.node_size / 2,
                                            fill=colour, outline=colour, tags= (f"Node {connected_node}",))
                    self.canvas.create_text(x_coord2, y_coord2, text=connected_node, font=("Helvetica", math.floor(self.node_size / 2.5)),
                                            fill="black", tags= (f"Node {connected_node} text",))

    def calculate_colour(self, heuristic):
        if heuristic >= (5 / 6) * math.sqrt(self.canvas.winfo_width() ** 2 + self.canvas.winfo_height() ** 2):
            red = 200
            green = 100
            blue = 100
            interpolation = ((heuristic - (5 / 6) * math.sqrt(
                self.canvas.winfo_width() ** 2 + self.canvas.winfo_height() ** 2)) /
                             ((1 / 6) * math.sqrt(self.canvas.winfo_width() ** 2 + self.canvas.winfo_height() ** 2)))
            green += (100 - round(interpolation * 100))
        elif (4 / 6) * math.sqrt(self.canvas.winfo_width() ** 2 + self.canvas.winfo_height() ** 2) <= heuristic < (5 / 6) * math.sqrt(self.canvas.winfo_width() ** 2 + self.canvas.winfo_height() ** 2):
            red = 200
            green = 200
            blue = 100
            interpolation = ((heuristic - (4 / 6) * math.sqrt(
                self.canvas.winfo_width() ** 2 + self.canvas.winfo_height() ** 2)) /
                             ((1 / 6) * math.sqrt(self.canvas.winfo_width() ** 2 + self.canvas.winfo_height() ** 2)))
            red -= (100 - round(interpolation * 100))
        elif (3 / 6) * math.sqrt(self.canvas.winfo_width() ** 2 + self.canvas.winfo_height() ** 2) <= heuristic < (4 / 6) * math.sqrt(self.canvas.winfo_width() ** 2 + self.canvas.winfo_height() ** 2):
            red = 100
            green = 200
            blue = 100
            interpolation = ((heuristic - (3 / 6) * math.sqrt(
                self.canvas.winfo_width() ** 2 + self.canvas.winfo_height() ** 2)) /
                             ((1 / 6) * math.sqrt(self.canvas.winfo_width() ** 2 + self.canvas.winfo_height() ** 2)))
            blue += (100 - round(interpolation * 100))
        elif (2 / 6) * math.sqrt(self.canvas.winfo_width() ** 2 + self.canvas.winfo_height() ** 2) <= heuristic < (3 / 6) * math.sqrt(self.canvas.winfo_width() ** 2 + self.canvas.winfo_height() ** 2):
            red = 100
            green = 200
            blue = 200
            interpolation = ((heuristic - (2 / 6) * math.sqrt(
                self.canvas.winfo_width() ** 2 + self.canvas.winfo_height() ** 2)) /
                             ((1 / 6) * math.sqrt(self.canvas.winfo_width() ** 2 + self.canvas.winfo_height() ** 2)))
            green -= (100 - round(interpolation * 100))
        elif (1 / 6) * math.sqrt(self.canvas.winfo_width() ** 2 + self.canvas.winfo_height() ** 2) <= heuristic < (2 / 6) * math.sqrt(self.canvas.winfo_width() ** 2 + self.canvas.winfo_height() ** 2):
            red = 100
            green = 100
            blue = 200
            interpolation = ((heuristic - (1 / 6) * math.sqrt(
                self.canvas.winfo_width() ** 2 + self.canvas.winfo_height() ** 2)) /
                             ((1 / 6) * math.sqrt(self.canvas.winfo_width() ** 2 + self.canvas.winfo_height() ** 2)))
            red += (100 - round(interpolation * 100))
        else:
            red = 200
            green = 100
            blue = 200
            interpolation = (heuristic /
                             ((1 / 6) * math.sqrt(self.canvas.winfo_width() ** 2 + self.canvas.winfo_height() ** 2)))
            blue -= (100 - round(interpolation * 100))

        return "#" + str(hex(red).split("x")[-1]) + str(hex(green).split("x")[-1]) + str(hex(blue).split("x")[-1])