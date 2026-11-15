import pandas as pd
import matplotlib.pyplot as plt

def graph():
    
    data = pd.read_csv("graph.csv")
    
    plt.figure()
    plt.plot(data["x"], data["y"])
    plt.axhline(0, linewidth=0.2)
    plt.xlim(left=0)
    plt.title("y = sin(x)")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.savefig("graph.png", dpi=150)
    
if __name__ == "__main__":
    graph()
    
    
    
