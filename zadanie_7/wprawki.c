#include <stdio.h>
#include <stdlib.h>


static void print_array(const int *array, int n) {
    for (int i = 0; i < n; i++) {
        printf("%d ", array[i]);
    }
    if (n == 0) {
        printf("(pusta)");
    }
    printf("\n");
}

/* 2 */
int *copy_array(const int *source, int n) {
    if (source == NULL || n <= 0)
        return NULL;
    int *copy = calloc(n, sizeof(int));
    if (copy == NULL)
        return NULL;
    for (int i = 0; i < n; i++)
        copy[i] = source[i];
    return copy;
}

/* 3 */
int *create_buffer(int n) {
    if (n <= 0)
        return NULL;
    int *buffer = calloc(n, sizeof(int));
    if (buffer == NULL)
        return NULL;
    for (int i = 0; i < n; i++)
        buffer[i] = i + 1;
    return buffer;
}

/* 4 */
int *filter_array(const int *data, int n, int threshold, int *result_count) {
    if (result_count == NULL)
        return NULL;
    *result_count = 0;
    if (data == NULL || n <= 0)
        return NULL;
    int count = 0;
    for (int i = 0; i < n; i++)
        if (data[i] > threshold)
            count++;
    if (count == 0)
        return NULL;
    int *result = calloc(count, sizeof(int));
    if (result == NULL)
        return NULL;
    int j = 0;
    for (int i = 0; i < n; i++)
        if (data[i] > threshold)
            result[j++] = data[i];
    *result_count = count;
    return result;
}

/* 6 */
typedef struct {
    int id;
    int count;
    double *values;
} MeasurementSeries;

int init_series(MeasurementSeries *series, int id, int n) {
    if (series == NULL)
        return 0;
    series->id = id;
    series->count = 0;
    series->values = NULL;
    if (n <= 0)
        return 0;
    series->values = calloc(n, sizeof(double));
    if (series->values == NULL)
        return 0;
    series->count = n;
    return 1;
}

void print_series(const MeasurementSeries *series) {
    if (series == NULL)
        return;
    printf("Seria %d:", series->id);
    for (int i = 0; i < series->count; i++)
        printf(" %.2f", series->values[i]);
    putchar('\n');
}

void destroy_series(MeasurementSeries *series) {
    if (series == NULL)
        return;
    free(series->values);
    series->values = NULL;
    series->count = 0;
}

int main(void) {
    puts("2. Kopia tablicy");
    int *source = malloc(5 * sizeof *source);
    if (source == NULL)
        return 1;
    for (int i = 0; i < 5; i++)
        source[i] = i + 1;
    int *copy = copy_array(source, 5);
    if (copy == NULL) {
        free(source);
        return 1;
    }
    copy[0] = 100;
    copy[4] = 500;
    printf("Oryginal: ");
    print_array(source, 5);
    printf("Kopia:    ");
    print_array(copy, 5);
    free(source);
    printf("Kopia po zwolnieniu oryginalu: ");
    print_array(copy, 5);
    free(copy);

    puts("\n3. Bufor");
    int *buffer = create_buffer(5);
    if (buffer == NULL)
        return 1;
    print_array(buffer, 5);
    free(buffer);

    puts("\n4. Filtrowanie");
    const int measurements[] = {12, 85, 34, 91, 20, 76, 100};
    const int thresholds[] = {80, 0, 100};
    for (int i = 0; i < 3; i++) {
        int count = 0;
        int *result = filter_array(measurements, 7, thresholds[i], &count);
        printf("Prog %d, liczba %d: ", thresholds[i], count);
        print_array(result, count);
        free(result);
    }

    puts("\n5. Poprawione granice petli");
    int *data = malloc(5 * sizeof *data);
    if (data == NULL)
        return 1;
    for (int i = 0; i < 5; i++)
        data[i] = i * 10;
    print_array(data, 5);
    free(data);

    puts("\n6. Serie pomiarow");
    MeasurementSeries first = {0};
    MeasurementSeries second = {0};
    int first_ok = init_series(&first, 1, 3);
    int second_ok = init_series(&second, 2, 5);
    if (first_ok == 0 || second_ok == 0) {
        printf("Blad przydzielania pamieci.\n");
        destroy_series(&first);
        destroy_series(&second);
        return 1;
    }
    for (int i = 0; i < first.count; i++)
        first.values[i] = 1.5 + i;
    for (int i = 0; i < second.count; i++)
        second.values[i] = 10.0 + i * 0.5;
    print_series(&first);
    print_series(&second);
    destroy_series(&first);
    puts("Po zwolnieniu pierwszej:");
    print_series(&second);
    destroy_series(&second);
    return 0;
}


