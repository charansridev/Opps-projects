class CPU:
    def __init__(self, brand, cores):
        self.brand = brand
        self.cores = cores

    def process(self):
        print("Brand is processing with X cores.")


class GPU:
    def __init__(self, brand, vram):
        self.brand = brand
        self.vram = vram

    def render(self):
        print("Brand is rendering graphics...")


class RAM:
    def __init__(self, size):
        self.size = size

    def load(self):
        print("Loading data into memory...")


class Computer:
    def __init__(self, cpu_obj, gpu_obj, ram_obj):
        self.cpu = cpu_obj
        self.gpu = gpu_obj
        self.ram = ram_obj

    def boot(self):
        print("🖥️  System Booting...")
        self.cpu.process()
        self.ram.load()
        self.gpu.render()
        print("✅ System Online.\n")


# --- TEST CASES ---

print("--- Building the Parts (Components) ---")
# 1. Create the independent parts first
my_cpu = CPU("Intel Core i9", 16)
my_gpu = GPU("NVIDIA RTX 4090", "24GB")
my_ram = RAM("32GB")
print("Parts acquired.")

print("\n--- Assembling the PC (Composition) ---")
# 2. Build the Computer by passing the parts into it
gaming_rig = Computer(my_cpu, my_gpu, my_ram)

print("\n--- Powering On ---")
# 3. Boot it up
gaming_rig.boot()
