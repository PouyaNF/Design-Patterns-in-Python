# Product
class Computer:
    def __init__(self):
        self.cpu = None
        self.ram = None
        self.storage = None

    def __str__(self):
        return f"CPU: {self.cpu}, RAM: {self.ram}, Storage: {self.storage}"

# Builder
class ComputerBuilder:
    def __init__(self):
        self.computer = Computer()

    def set_cpu(self, cpu):
        self.computer.cpu = cpu
        return self

    def set_ram(self, ram):
        self.computer.ram = ram
        return self

    def set_storage(self, storage):
        self.computer.storage = storage
        return self

    def build(self):
        return self.computer

# Director (optional, but common)
class Director:
    def __init__(self, builder):
        self.builder = builder

    def build_gaming_pc(self):
        return self.builder.set_cpu("Intel i9").set_ram("32GB").set_storage("2TB SSD").build()

    def build_office_pc(self):
        return self.builder.set_cpu("Intel i5").set_ram("8GB").set_storage("512GB SSD").build()

# Client code
builder = ComputerBuilder()
director = Director(builder)

gaming_pc = director.build_gaming_pc()
print(gaming_pc)
# Output: CPU: Intel i9, RAM: 32GB, Storage: 2TB SSD

office_pc = director.build_office_pc()
print(office_pc)
# Output: CPU: Intel i5, RAM: 8GB, Storage: 512GB SSD
