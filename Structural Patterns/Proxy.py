# Real subject - a heavy object
class Image:
    def __init__(self, filename):
        print(f"Loading image from file: {filename}")
        self.filename = filename

    def display(self):
        print(f"Displaying {self.filename}")

# Proxy - controls access to the real image
class ImageProxy:
    def __init__(self, filename):
        self.filename = filename
        self._image = None  # Image not loaded yet

    def display(self):
        if self._image is None:
            print("Image not loaded yet. Loading now...")
            self._image = Image(self.filename)
        else:
            print("Image already loaded. Using cached version.")
        self._image.display()

# Client code
image = ImageProxy("photo.png")
print("Image proxy created.")

# Image will be loaded only when display() is called
image.display()
print("Calling display again...")
image.display()

# Output:
# Image proxy created.
# Image not loaded yet. Loading now...
# Loading image from file: photo.png
# Displaying photo.png
# Calling display again...
# Image already loaded. Using cached version.
# Displaying photo.png
