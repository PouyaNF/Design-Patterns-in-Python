# Subsystem A
class CPU:
    def freeze(self):
        print("Freezing CPU")

    def jump(self, position):
        print(f"Jumping to address {position}")

    def execute(self):
        print("Executing CPU instructions")

# Subsystem B
class Memory:
    def load(self, position, data):
        print(f"Loading data '{data}' into memory at address {position}")

# Subsystem C
class HardDrive:
    def read(self, sector):
        print(f"Reading sector {sector} from hard drive")
        return f"Data from sector {sector}"

# Facade
class ComputerFacade:
    def __init__(self):
        self.cpu = CPU()
        self.memory = Memory()
        self.hard_drive = HardDrive()

    def start(self):
        self.cpu.freeze()
        data = self.hard_drive.read("100")
        self.memory.load("100", data)
        self.cpu.jump("100")
        self.cpu.execute()

# Client code
computer = ComputerFacade()
computer.start()
# Output:
# Freezing CPU
# Reading sector 100 from hard drive
# Loading data 'Data from sector 100' into memory at address 100
# Jumping to address 100
# Executing CPU instructions
