#include <stdio.h>
#include <stdlib.h>

/* ustawiane na 1 w testach, zeby udawac ze malloc/realloc sie nie udal */
int test_bledu_alokacji = 0;

/* 1 = funkcje wypisuja tez komunikaty o powiekszaniu tablic do testow */
int tryb_testowy = 0;

typedef struct{
    int id;
    char nazwa[50];
    double maksymalna_wartosc;
    double *pomiary;
    int liczba_pomiarow;
    int pojemnosc_pomiarow;
} Urzadzenie;

typedef struct{
    Urzadzenie *tab;
    int liczba;
    int pojemnosc;
    int kolejne_id;
} System;

int utworz_system(System *s){
    s->liczba = 0;
    s->pojemnosc = 2;
    s->kolejne_id = 1;
    s->tab = malloc((size_t)s->pojemnosc * sizeof(Urzadzenie));

    if(s->tab == NULL){
        s->pojemnosc = 0;
        return 0;
    }
    return 1;
}

int znajdz_indeks(const System *s, int id){
    for(int i = 0; i < s->liczba; i++){
        if(s->tab[i].id == id){
            return i;
        }
    }
    return -1;
}

int dodaj_urzadzenie(System *s, const char *nazwa, double maksymalna){
    if(nazwa == NULL || nazwa[0] == '\0'){
        printf("Niepoprawna nazwa urzadzenia.\n");
        return 0;
    }

    if(s->liczba == s->pojemnosc){
        int nowa_pojemnosc = s->pojemnosc * 2;
        Urzadzenie *nowa = NULL;

        if(!test_bledu_alokacji){
            nowa = realloc(s->tab, (size_t)nowa_pojemnosc * sizeof(Urzadzenie));
        }

        if(nowa == NULL){
            printf("Nie udalo sie powiekszyc tablicy urzadzen.\n");
            return 0;
        }

        s->tab = nowa;
        s->pojemnosc = nowa_pojemnosc;
        if(tryb_testowy){
            printf("Tablica urzadzen powiekszona do %d.\n", s->pojemnosc);
        }
    }

    Urzadzenie *u = &s->tab[s->liczba];

    u->id = s->kolejne_id;

    int i = 0;
    while(nazwa[i] != '\0' && i < 49){
        u->nazwa[i] = nazwa[i];
        i++;
    }
    u->nazwa[i] = '\0';

    u->maksymalna_wartosc = maksymalna;
    u->pomiary = NULL;        
    u->liczba_pomiarow = 0;
    u->pojemnosc_pomiarow = 0;

    s->liczba++;
    s->kolejne_id++;

    return u->id;
}

int dodaj_pomiar(System *s, int id, double wartosc){
    int k = znajdz_indeks(s, id);

    if(k == -1){
        printf("Nie ma urzadzenia o ID %d.\n", id);
        return 0;
    }

    Urzadzenie *u = &s->tab[k];

    if(u->pomiary == NULL){
    
        double *nowe = NULL;

        if(!test_bledu_alokacji){
            nowe = malloc(2 * sizeof(double));
        }

        if(nowe == NULL){
            printf("Nie udalo sie przydzielic pamieci na pomiary (ID %d).\n", id);
            return 0;
        }

        u->pomiary = nowe;
        u->pojemnosc_pomiarow = 2;
    }
    else if(u->liczba_pomiarow == u->pojemnosc_pomiarow){
        int nowa_pojemnosc = u->pojemnosc_pomiarow * 2;
        double *nowe = NULL;

        if(!test_bledu_alokacji){
            nowe = realloc(u->pomiary, (size_t)nowa_pojemnosc * sizeof(double));
        }

        if(nowe == NULL){
            printf("Nie udalo sie powiekszyc tablicy pomiarow (ID %d).\n", id);
            return 0;
        }

        u->pomiary = nowe;
        u->pojemnosc_pomiarow = nowa_pojemnosc;
        if(tryb_testowy){
            printf("Tablica pomiarow ID %d powiekszona do %d.\n", id, u->pojemnosc_pomiarow);
        }
    }

    u->pomiary[u->liczba_pomiarow] = wartosc;
    u->liczba_pomiarow++;

    return 1;
}

void pokaz_urzadzenie(const Urzadzenie *u){
    printf("ID %d: %s (max %.2f), pomiary %d/%d:", u->id, u->nazwa,
           u->maksymalna_wartosc, u->liczba_pomiarow, u->pojemnosc_pomiarow);

    if(u->liczba_pomiarow == 0){
        printf(" brak");
    }

    for(int i = 0; i < u->liczba_pomiarow; i++){
        printf(" %.2f", u->pomiary[i]);
    }
    printf("\n");
}

void pokaz_wszystkie(const System *s){
    if(s->liczba == 0){
        printf("System jest pusty.\n");
        return;
    }

    for(int i = 0; i < s->liczba; i++){
        pokaz_urzadzenie(&s->tab[i]);
    }
}

void szukaj_urzadzenia(const System *s, int id){
    int k = znajdz_indeks(s, id);

    if(k == -1){
        printf("Nie znaleziono urzadzenia o ID %d.\n", id);
        return;
    }

    pokaz_urzadzenie(&s->tab[k]);
}

void statystyki(const System *s, int id){
    int k = znajdz_indeks(s, id);

    if(k == -1){
        printf("Nie ma urzadzenia o ID %d.\n", id);
        return;
    }

    const Urzadzenie *u = &s->tab[k];

    if(u->liczba_pomiarow == 0){
        printf("Urzadzenie ID %d (%s) nie ma pomiarow.\n", u->id, u->nazwa);
        return;
    }

    double suma = 0;
    double min = u->pomiary[0];
    double max = u->pomiary[0];

    for(int i = 0; i < u->liczba_pomiarow; i++){
        suma = suma + u->pomiary[i];

        if(u->pomiary[i] < min){
            min = u->pomiary[i];
        }
        if(u->pomiary[i] > max){
            max = u->pomiary[i];
        }
    }

    printf("ID %d (%s): srednia %.2f, min %.2f, max %.2f\n",
           u->id, u->nazwa, suma / u->liczba_pomiarow, min, max);
}

void przekroczenia(const System *s){
    int znaleziono = 0;

    for(int i = 0; i < s->liczba; i++){
        int ile = 0;

        for(int j = 0; j < s->tab[i].liczba_pomiarow; j++){
            if(s->tab[i].pomiary[j] > s->tab[i].maksymalna_wartosc){
                ile++;
            }
        }

        if(ile > 0){
            printf("ID %d (%s): %d pomiar(y) ponad %.2f\n", s->tab[i].id,
                   s->tab[i].nazwa, ile, s->tab[i].maksymalna_wartosc);
            znaleziono = 1;
        }
    }

    if(znaleziono == 0){
        printf("Brak przekroczen.\n");
    }
}

int wyczysc_pomiary(System *s, int id){
    int k = znajdz_indeks(s, id);

    if(k == -1){
        printf("Nie ma urzadzenia o ID %d.\n", id);
        return 0;
    }

    free(s->tab[k].pomiary);
    s->tab[k].pomiary = NULL;
    s->tab[k].liczba_pomiarow = 0;
    s->tab[k].pojemnosc_pomiarow = 0;

    return 1;
}

int usun_urzadzenie(System *s, int id){
    int k = znajdz_indeks(s, id);

    if(k == -1){
        printf("Nie ma urzadzenia o ID %d.\n", id);
        return 0;
    }

    free(s->tab[k].pomiary);

    for(int j = k; j < s->liczba - 1; j++){
        s->tab[j] = s->tab[j + 1];
    }

    s->liczba--;
    return 1;
}

void raport_pamieci(const System *s){
    int suma_pomiarow = 0;
    int bajty_pomiarow = 0;
    int bajty_urzadzen = s->pojemnosc * (int)sizeof(Urzadzenie);

    printf("Urzadzenia: %d / pojemnosc %d\n", s->liczba, s->pojemnosc);

    for(int i = 0; i < s->liczba; i++){
        printf("  ID %d (%s): pomiary %d / pojemnosc %d\n", s->tab[i].id,
               s->tab[i].nazwa, s->tab[i].liczba_pomiarow, s->tab[i].pojemnosc_pomiarow);

        suma_pomiarow = suma_pomiarow + s->tab[i].liczba_pomiarow;
        bajty_pomiarow = bajty_pomiarow + s->tab[i].pojemnosc_pomiarow * (int)sizeof(double);
    }

    printf("Lacznie pomiarow: %d\n", suma_pomiarow);
    printf("Bajty na tablice urzadzen: %d\n", bajty_urzadzen);
    printf("Bajty na tablice pomiarow: %d\n", bajty_pomiarow);
    printf("Lacznie pamieci dynamicznej: %d B\n", bajty_urzadzen + bajty_pomiarow);
}

void zwolnij_system(System *s){
    for(int i = 0; i < s->liczba; i++){
        free(s->tab[i].pomiary);
        s->tab[i].pomiary = NULL;
    }

    free(s->tab);
    s->tab = NULL;
    s->liczba = 0;
    s->pojemnosc = 0;
}

int main(void){
    System s;

    if(!utworz_system(&s)){
        printf("Nie udalo sie utworzyc systemu.\n");
        return 1;
    }

    int temp = dodaj_urzadzenie(&s, "Czujnik temperatury", 80.0);
    int cisn = dodaj_urzadzenie(&s, "Cisnienie kadluba", 5.0);
    int sonar = dodaj_urzadzenie(&s, "Sonar", 200.0);
    int energia = dodaj_urzadzenie(&s, "Zuzycie energii", 50.0);

    dodaj_pomiar(&s, temp, 21.5);
    dodaj_pomiar(&s, temp, 35.0);
    dodaj_pomiar(&s, temp, 85.2);
    dodaj_pomiar(&s, temp, 60.0);
    dodaj_pomiar(&s, temp, 90.1);

    dodaj_pomiar(&s, cisn, 3.2);
    dodaj_pomiar(&s, cisn, 4.8);
    dodaj_pomiar(&s, cisn, 4.1);

    dodaj_pomiar(&s, sonar, 150.0);
    dodaj_pomiar(&s, sonar, 210.0);

    printf("URZADZENIA\n");
    pokaz_wszystkie(&s);

    printf("\nSTATYSTYKI\n");
    statystyki(&s, temp);
    statystyki(&s, cisn);
    statystyki(&s, sonar);
    statystyki(&s, energia);

    printf("\nPRZEKROCZENIA\n");
    przekroczenia(&s);

    printf("\nRAPORT PAMIECI\n");
    raport_pamieci(&s);

    /* ```````````````````` TESTY ```````````````````````` */
    // tryb_testowy = 1;

    // printf("PUSTY SYSTEM\n");
    // pokaz_wszystkie(&s);
    // raport_pamieci(&s);
    // statystyki(&s, 1);
    // przekroczenia(&s);

    // printf("\nDODAWANIE URZADZEN\n");
    // dodaj_urzadzenie(&s, "Czujnik temperatury", 80.0);
    // dodaj_urzadzenie(&s, "Cisnienie kadluba", 5.0);
    // dodaj_urzadzenie(&s, "Sonar", 200.0);          // tu tablica 2 -> 4
    // dodaj_urzadzenie(&s, "Zuzycie energii", 50.0);
    // dodaj_urzadzenie(&s, "Wilgotnosc", 70.0);      // tu tablica 4 -> 8
    // dodaj_urzadzenie(&s, "", 10.0);                // niepoprawna nazwa
    // pokaz_wszystkie(&s);

    // printf("\nURZADZENIE BEZ POMIAROW\n");
    // szukaj_urzadzenia(&s, 4);
    // statystyki(&s, 4);

    // printf("\nDODAWANIE POMIAROW\n");
    // double temperatury[7] = {21.5, 35.0, 79.9, 85.2, 60.0, 90.1, 40.0};
    // for(int i = 0; i < 7; i++){
    //     dodaj_pomiar(&s, 1, temperatury[i]);       // 2 -> 4 -> 8
    // }
    // dodaj_pomiar(&s, 2, 3.2);
    // dodaj_pomiar(&s, 2, 4.8);
    // dodaj_pomiar(&s, 2, 4.9);
    // dodaj_pomiar(&s, 2, 4.1);                      // 4/4 - pelna
    // dodaj_pomiar(&s, 3, 150.0);
    // dodaj_pomiar(&s, 5, 72.5);
    // dodaj_pomiar(&s, 5, 65.0);
    // dodaj_pomiar(&s, 99, 1.0);                     // nie istnieje
    // pokaz_wszystkie(&s);

    // printf("\nSZUKANIE I STATYSTYKI\n");
    // szukaj_urzadzenia(&s, 3);
    // szukaj_urzadzenia(&s, 99);
    // statystyki(&s, 1);
    // statystyki(&s, 2);
    // statystyki(&s, 99);

    // printf("\nPRZEKROCZENIA\n");
    // przekroczenia(&s);

    // printf("\nRAPORT\n");
    // raport_pamieci(&s);

    // printf("\nTEST BLEDU ALOKACJI\n");
    // dodaj_urzadzenie(&s, "Radar", 300.0);
    // dodaj_urzadzenie(&s, "Zyroskop", 1.0);
    // dodaj_urzadzenie(&s, "Silnik", 95.0);          // 8/8 - pelna
    // test_bledu_alokacji = 1;
    // if(!dodaj_urzadzenie(&s, "Kamera", 10.0)){
    //     printf("Urzadzenie nie zostalo dodane.\n");
    // }
    // if(!dodaj_pomiar(&s, 2, 5.5)){                  // pelna tablica pomiarow
    //     printf("Pomiar nie zostal dodany.\n");
    // }
    // if(!dodaj_pomiar(&s, 4, 10.0)){                 // pierwszy pomiar - malloc
    //     printf("Pomiar nie zostal dodany.\n");
    // }
    // test_bledu_alokacji = 0;
    // printf("Dane po nieudanych alokacjach:\n");
    // pokaz_wszystkie(&s);

    // printf("\nCZYSZCZENIE HISTORII\n");
    // wyczysc_pomiary(&s, 1);
    // wyczysc_pomiary(&s, 99);
    // szukaj_urzadzenia(&s, 1);
    // statystyki(&s, 1);
    // dodaj_pomiar(&s, 1, 22.0);                     // znowu dziala od zera
    // szukaj_urzadzenia(&s, 1);

    // printf("\nUSUWANIE URZADZEN\n");
    // usun_urzadzenie(&s, 2);                        // ze srodka, mial pomiary
    // usun_urzadzenie(&s, 1);                        // pierwsze
    // usun_urzadzenie(&s, 8);                        // ostatnie
    // usun_urzadzenie(&s, 99);                       // nie istnieje
    // pokaz_wszystkie(&s);

    // printf("\nDODANIE PO USUNIECIU\n");
    // int nowe_id = dodaj_urzadzenie(&s, "Kamera", 10.0);
    // dodaj_pomiar(&s, nowe_id, 12.0);
    // dodaj_pomiar(&s, 3, 210.0);                    // stare urzadzenie dalej dziala
    // pokaz_wszystkie(&s);

    // printf("\nPRZEKROCZENIA\n");
    // przekroczenia(&s);

    // printf("\nRAPORT KONCOWY\n");
    // raport_pamieci(&s);

    zwolnij_system(&s);
    return 0;
}
