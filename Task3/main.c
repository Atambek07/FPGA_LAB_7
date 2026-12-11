#include <avr/io.h>      // библиотека ввода-вывода
#include <util/delay.h>  // библиотека с функцией задержки _delay_ms

// 8 светодиодов на порту D (PD0...PD7): поочерёдно зажигаем, затем поочерёдно гасим.
int main(void)
{
    DDRD = 0b11111111;          // все линии порта D на вывод
my_label:
    PORTD = 0b00000000;         // все светодиоды погашены
    _delay_ms(200);
    PORTD = 0b00000001; _delay_ms(200);   // зажигаем PD0
    PORTD = 0b00000011; _delay_ms(200);   // + PD1
    PORTD = 0b00000111; _delay_ms(200);   // + PD2
    PORTD = 0b00001111; _delay_ms(200);   // + PD3
    PORTD = 0b00011111; _delay_ms(200);   // + PD4
    PORTD = 0b00111111; _delay_ms(200);   // + PD5
    PORTD = 0b01111111; _delay_ms(200);   // + PD6
    PORTD = 0b11111111; _delay_ms(200);   // + PD7, горят все
    PORTD = 0b11111110; _delay_ms(200);   // гасим PD0
    PORTD = 0b11111100; _delay_ms(200);   // гасим PD1
    PORTD = 0b11111000; _delay_ms(200);   // гасим PD2
    PORTD = 0b11110000; _delay_ms(200);   // гасим PD3
    PORTD = 0b11100000; _delay_ms(200);   // гасим PD4
    PORTD = 0b11000000; _delay_ms(200);   // гасим PD5
    PORTD = 0b10000000; _delay_ms(200);   // гасим PD6
    goto my_label;                        // PD7 гаснет в начале цикла
}
