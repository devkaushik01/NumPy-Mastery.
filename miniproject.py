import numpy as np
random_integers = np.random.randint(0,101,20)
avg = np.mean(random_integers)
print(avg)

filtered_random_integers = random_integers[random_integers> avg]
print(filtered_random_integers)
