"""Module principal pour tester les nombres premiers."""

from math import sqrt

def isprime(p):
    """Retourne True si p est un nombre premier, False sinon."""
    if p < 2:
        return False
    for i in range(2, int(sqrt(p)) + 1):
        if p % i == 0:
            return False
    return True

def main():
    """Affiche tous les nombres premiers entre 0 et 99."""
    for n in range(100):
        if isprime(n):
            print(n, end=", ")
    print()

if __name__ == "__main__":
    main()