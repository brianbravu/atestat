#pragma once

inline bool palindrom(char* x)
{
    for (int i = 0; i<strlen(x) / 2; i++)
        if (x[i] != x[strlen(x) - i - 1])
}
