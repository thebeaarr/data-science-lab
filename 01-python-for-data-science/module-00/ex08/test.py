from time import sleep 
from tqdm import tqdm
from Loading import ft_tqdm
import os 
def main():

    for elemn in ft_tqdm(range(333)):
        sleep(0.005)
    print()
    for elemn in tqdm(range(333)):
        sleep(0.005)

if __name__ == "__main__":
    main()