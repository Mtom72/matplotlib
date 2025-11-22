import matplotlib.pyplot as plt

x = [5,6,7]
y = [1,2,3]
n = -1

for i in x:
    plt.plot(i)
    n =+ 1
    plt.plot(y[n])
    plt.xlabel('X')
    plt.ylabel('y')
    plt.savefig(f"glaf_{n}")

    
    
    
