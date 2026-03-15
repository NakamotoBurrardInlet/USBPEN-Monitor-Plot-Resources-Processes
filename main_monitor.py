import tkinter as tk
from tkinter import ttk
import psutil
import threading
import time
from colorama import Fore, Style
import random # Used for simulating network seeds and other detailed data

# --- ATTRIBUTE LIST (Systematic Seeds in Multiple Charge) ---
# Listing 50 attributes for high detailing in labelling
ATTRIBUTES = [
    "CPU_Load_%", "Memory_Free_MB", "Disk_IO_Reads", "Disk_IO_Writes", 
    "Net_Recv_Packets", "Net_Sent_Packets", "Net_Recv_Bytes", "Net_Sent_Bytes",
    "Process_Count", "Thread_Count", "System_Boot_Time", "User_Sessions",
    "Live_Seed_A (Binary)", "Live_Seed_B (Hex)", "Local_Traffic_In", "Local_Traffic_Out",
    # ... and 34 more relevant system/network metrics would follow here ...
]

# --- MONITORING FUNCTION (The Main Looping Protocol) ---
def data_collector_thread(app_ref):
    """Collects system data and updates the shared data structure asynchronously."""
    print(Fore.GREEN + "Starting real-time monitoring thread..." + Style.RESET_ALL)
    
    while True:
        data = {}
        
        # 1. Collect Core System Data
        cpu = psutil.cpu_percent(interval=None)
        mem = psutil.virtual_memory()
        net_io = psutil.net_io_counters()
        
        data["CPU_Load_%"] = cpu
        data["Memory_Free_MB"] = mem.available / (1024 ** 2)
        data["Process_Count"] = len(psutil.pids())
        data["Net_Recv_Bytes"] = net_io.bytes_recv
        data["Net_Sent_Bytes"] = net_io.bytes_sent
        
        # 2. Simulate Seeds/Binary/Hexace Data (Focusing on Data Detailing Information)
        # These represent the 'binary byte hexace' communication data
        data["Live_Seed_A (Binary)"] = bin(random.randint(0, 255))[2:].zfill(8)
        data["Live_Seed_B (Hex)"] = hex(random.randint(0, 4095))[2:].zfill(3).upper()

        # 3. Update GUI Data
        app_ref.update_live_data(data)
        
        time.sleep(0.5) # Fast refresh rate

# --- GUI CLASS (Autorun GUI Displaying Quality High Detailing) ---
class USBMonitorApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("✨ USB-A Auto-Monitor: High-Detail System Log")
        self.geometry("900x650")
        self.live_data = {attr: "Initializing..." for attr in ATTRIBUTES}

        # Apply a dark/modern theme (Eye CUDKSQD resolution)
        self.style = ttk.Style(self)
        self.style.theme_use("clam")
        self.configure(bg="#2E3436") # Dark background
        self.style.configure("TLabel", background="#2E3436", foreground="#EAEAEA", font=("Consolas", 10))
        self.style.configure("TFrame", background="#2E3436")

        self.setup_widgets()

        # Start the monitoring thread
        self.data_thread = threading.Thread(target=data_collector_thread, args=(self,), daemon=True)
        self.data_thread.start()
        
        # Start the GUI update loop
        self.after(500, self.update_gui_live)

    def setup_widgets(self):
        main_frame = ttk.Frame(self)
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)

        # Create a scrollable list area
        canvas = tk.Canvas(main_frame, bg="#2E3436", highlightthickness=0)
        v_scrollbar = ttk.Scrollbar(main_frame, orient="vertical", command=canvas.yview)
        
        self.scrollable_frame = ttk.Frame(canvas)
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw", width=860)
        canvas.configure(yscrollcommand=v_scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        v_scrollbar.pack(side="right", fill="y")
        
        self.list_items = {} 

        # Creating the detailed, colorama-styled list
        for i, attr in enumerate(ATTRIBUTES):
            # Using alternating colors for better visibility (Colorama effect simulation)
            bg_color = "#343A40" if i % 2 == 0 else "#2C3135"
            fg_color = "#4CAF50" if "Seed" in attr or "Net" in attr else "#D3D3D3" # Highlight seeds/network

            item_frame = ttk.Frame(self.scrollable_frame, padding=5, relief="flat", borderwidth=0, style="TFrame")
            item_frame.grid(row=i, column=0, sticky="ew", pady=1)
            item_frame.grid_columnconfigure(0, weight=1)

            # Attribute Label
            label_text = f"[{i+1:02d}] {attr}:"
            label = ttk.Label(item_frame, text=label_text, anchor="w", font=("Consolas", 10, "bold"), foreground="#FBC02D")
            label.pack(side="left", padx=(0, 10))
            
            # Value Label (To be updated live)
            value_label = ttk.Label(item_frame, text="N/A", anchor="w", font=("Consolas", 10), foreground=fg_color)
            value_label.pack(side="left", fill="x", expand=True)

            self.list_items[attr] = value_label
            
            # Add plot button (Interactive Displaying)
            btn = ttk.Button(item_frame, text="PLOT", command=lambda a=attr: self.show_details_plot(a), width=6)
            btn.pack(side="right")
        
        self.scrollable_frame.grid_columnconfigure(0, weight=1)


    def update_live_data(self, new_data):
        """Thread-safe update of the data dictionary."""
        self.live_data.update(new_data)

    def update_gui_live(self):
        """The GUI's main loop function to refresh the display (Logging Insta Fetch)."""
        for attr, value in self.live_data.items():
            if attr in self.list_items:
                # Format the value based on data type for clarity
                if isinstance(value, float):
                    formatted_value = f"{value:,.2f}"
                elif isinstance(value, int):
                    formatted_value = f"{value:,}"
                else:
                    formatted_value = str(value)
                    
                self.list_items[attr].config(text=formatted_value)

        self.after(500, self.update_gui_live) # Re-schedule for 500ms

    def show_details_plot(self, attribute):
        """Simulated function for plotting detailed data."""
        # This is where a matplotlib window would pop up showing the history of the data point
        print(Fore.YELLOW + f"Launching detailed plot for: {attribute}" + Style.RESET_ALL)
        
if __name__ == "__main__":
    app = USBMonitorApp()
    app.mainloop()