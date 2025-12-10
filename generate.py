with open("artifact.txt", "w") as f:
	for i in range(100_00):
		print(i, file=f)
