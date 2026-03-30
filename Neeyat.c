#include <stdio.h>
#include <ctype.h>
#include <string.h>

#define MAX 10

int n; // number of productions
char productions[MAX][MAX];
char first[26][MAX]; // FIRST sets for A-Z

// Function to add symbol to FIRST set
void addToFirst(char result[], char value) {
    int i;
    for(i = 0; result[i] != '\0'; i++) {
        if(result[i] == value)
            return;
    }
    result[i] = value;
    result[i+1] = '\0';
}

// Recursive function to find FIRST
void findFirst(char c, int index) {
    // If terminal, add directly
    if(!isupper(c)) {
        addToFirst(first[index], c);
        return;
    }

    // Check productions
    for(int i = 0; i < n; i++) {
        if(productions[i][0] == c) {
            // RHS starts from index 2 (A=...)
            if(productions[i][2] == '#') {
                addToFirst(first[index], '#');
            } else {
                for(int j = 2; productions[i][j] != '\0'; j++) {
                    if(!isupper(productions[i][j])) {
                        addToFirst(first[index], productions[i][j]);
                        break;
                    } else {
                        findFirst(productions[i][j], productions[i][j] - 'A');
                        
                        // Add all except epsilon
                        for(int k = 0; first[productions[i][j] - 'A'][k] != '\0'; k++) {
                            if(first[productions[i][j] - 'A'][k] != '#') {
                                addToFirst(first[index], first[productions[i][j] - 'A'][k]);
                            }
                        }

                        // If epsilon not present, stop
                        int hasEpsilon = 0;
                        for(int k = 0; first[productions[i][j] - 'A'][k] != '\0'; k++) {
                            if(first[productions[i][j] - 'A'][k] == '#') {
                                hasEpsilon = 1;
                            }
                        }

                        if(!hasEpsilon)
                            break;

                        // If last symbol and epsilon present
                        if(productions[i][j+1] == '\0') {
                            addToFirst(first[index], '#');
                        }
                    }
                }
            }
        }
    }
}

int main() {
    printf("Enter number of productions: ");
    scanf("%d", &n);

    printf("Enter productions (e.g., E=TR):\n");
    for(int i = 0; i < n; i++) {
        scanf("%s", productions[i]);
    }

    // Initialize FIRST sets
    for(int i = 0; i < 26; i++) {
        first[i][0] = '\0';
    }

    // Compute FIRST sets
    for(int i = 0; i < n; i++) {
        findFirst(productions[i][0], productions[i][0] - 'A');
    }

    // Print FIRST sets
    printf("\nFIRST sets:\n");
    for(int i = 0; i < n; i++) {
        char nt = productions[i][0];
        printf("FIRST(%c) = { ", nt);
        for(int j = 0; first[nt - 'A'][j] != '\0'; j++) {
            printf("%c ", first[nt - 'A'][j]);
        }
        printf("}\n");
    }

    return 0;
}