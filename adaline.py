import numpy as np
inputs=np.array([
    [0,0],
    [0,1],
    [1,0],
    [1,1]
])
labels=np.array([0,0,0,1])
weights=np.zeros(2)
bias=0
learning_rate=0.5
epochs=5

for epoch in range(epochs):
  print(f"\n epoch{epoch+1}")
  for x,y in zip(inputs,labels):
    linear_output=np.dot(weights,x)+bias
    
    error=y-linear_output

    weights+=learning_rate*error*x
    bias+=learning_rate*error
    print(f"input:{x},target:{y},weights:{weights},bias:{bias}")

print("\n final weights:",weights)
print("final bias:",bias)

