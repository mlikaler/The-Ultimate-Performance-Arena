using System;

const int LIMIT = 10_000_000;

bool[] sieve = new bool[LIMIT + 1];

// Fill true
Array.Fill(sieve, true);

sieve[0] = false;
sieve[1] = false;

int sqrtLimit = (int)Math.Sqrt(LIMIT);

for (int i = 2; i <= sqrtLimit; i++)
{
    if (sieve[i])
    {
        for (int j = i * i; j <= LIMIT; j += i)
        {
            sieve[j] = false;
        }
    }
}

int count = 0;
for (int i = 0; i <= LIMIT; i++)
{
    if (sieve[i])
    {
        count++;
    }
}

Console.WriteLine($"Primes found: {count}");