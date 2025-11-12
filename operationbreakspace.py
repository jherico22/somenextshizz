package main

import (
    "fmt"
    "strings"
)

func main() {
    // Create a slice of words
    words := []string{"make", "it", "rain"}

    // Use strings.Builder for efficient concatenation
    var b strings.Builder
    for _, word := range words {
        b.WriteString(word + " ")
    }

    // Trim the trailing space and print
    fmt.Println(strings.TrimSpace(b.String()))
}
