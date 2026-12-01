#include <stdio.h>
#include <stdlib.h>

typedef struct {
    int id;
    char nazwa[50];
    double maksymalna_wartosc;
    double *pomiary;
    int liczba_pomiarow;
    int pojemnosc_pomiarow;
} Urzadzenie;

int main(void) {
    int liczba_urzadzen = 0;
    int pojemnosc_urzadzen = 2;

    Urzadzenie *urzadzenia = malloc(pojemnosc_urzadzen * sizeof(Urzadzenie));

    if (urzadzenia == NULL) {
        printf("Blad przydzielania pamieci.\n");
        return 1;
    }

    // Przykladowe nowe urzadzenie nie ma jeszcze tablicy pomiarow.
    urzadzenia[0] = (Urzadzenie){1, "Czujnik temperatury", 80.0, NULL, 0, 0};
    liczba_urzadzen++;

    printf("Liczba urzadzen: %d\n", liczba_urzadzen);
    printf("Pojemnosc tablicy urzadzen: %d\n", pojemnosc_urzadzen);
    printf("Urzadzenie: %s, liczba pomiarow: %d\n",
           urzadzenia[0].nazwa, urzadzenia[0].liczba_pomiarow);

    free(urzadzenia);
    return 0;
}
