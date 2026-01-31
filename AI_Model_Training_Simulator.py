from abc import ABC, abstractmethod

# 1. ABSTRACTION: Inherit from ABC to make it a strict blueprint


class Model(ABC):
    @abstractmethod
    def train(self, data):
        pass

    @abstractmethod
    def predict(self, input_data):
        pass

# 2. INHERITANCE: Concrete Class 1


class LinearRegression(Model):
    def __init__(self):
        # FIX: Initialize weights as None (we learn them later)
        self.__weights = None

    # FIX: Add 'data' argument to match parent
    def train(self, data):
        print(f"🔹 [LinearRegression] Fitting line to {data.type} data...")
        self.__weights = [0.5, 1.2]  # Simulate learning

    # FIX: Add 'input_data' argument to match parent
    def predict(self, input_data):
        print(f"🔹 [LinearRegression] Predicting value for {input_data}...")

# 2. INHERITANCE: Concrete Class 2


class NeuralNetwork(Model):
    def __init__(self):
        self.__weights = None

    def train(self, data):
        print(f"🔹 [NeuralNetwork] Training on {data.type} for 100 epochs...")
        self.__weights = "Tensors"

    def predict(self, input_data):
        print(f"🔹 [NeuralNetwork] Running inference on {input_data}...")

# 3. COMPONENT: The Data


class Dataset:
    def __init__(self, type):
        self.type = type

    def load(self):
        print(f"📂 Loading {self.type} data... Done.")

# 4. COMPOSITION: The System


class TrainingSystem:
    def __init__(self, model_obj, dataset_obj):
        self.model = model_obj
        self.dataset = dataset_obj

    def start(self):
        print("\n--- System Initialization ---")
        self.dataset.load()
        # This works because of Polymorphism (it treats all models the same)
        self.model.train(self.dataset)
        print("✅ System Report: Training Complete.")

# --- TEST CASES ---


# 1. Setup Data
housing_data = Dataset("House Prices")
image_data = Dataset("Cat Images")

# 2. Setup Models (No arguments needed now)
lr = LinearRegression()
nn = NeuralNetwork()

# 3. Build Systems (Composition)
# Scenario A: Simple Regression
sys1 = TrainingSystem(lr, housing_data)
sys1.start()
lr.predict(1500)

# Scenario B: Deep Learning
sys2 = TrainingSystem(nn, image_data)
sys2.start()
nn.predict("image_01.jpg")
