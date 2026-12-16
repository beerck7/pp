queue = ["printer", "monitor", "keyboard", "projector"]

print(f"Pierwsze: {queue[0]}")
print(f"Ostatnie: {queue[-1]}")
print(f"Dlugosc: {len(queue)}")

queue[1] = "scanner"
queue.append("router")
print(queue)
