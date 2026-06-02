class Cell:
	def __init__(self):
		self.data = 0
		self.borrador = []

	def passdata(self,idx):
		self.data = self.borrador[idx]

class Chunk:
	def __init__(self):
		self.cells=[Cell() for _ in range(3)]
		self.sig=None
		self.bottom=None

	def suma(self):
		suma =0
		for cell in self.cells:
			suma+=cell.data
		return suma
class Square:
	def __init__(self):
		self.chunks=[Chunk() for _ in range(3)]

	def 
class Arrow:
	def __init__(self):
		self.chunks=[Chunk()for _ in range (3) ]
