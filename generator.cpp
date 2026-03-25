#include <iostream>
#include <fstream>
#include <cstdlib>
#include <ctime>

int main() {
    std::ofstream logFile("flight_log.csv");
    logFile << "timestamp_ms,altitude_m\n";
    
    std::srand(std::time(0));
    float base_altitude = 10.0; // Hovering at 10 meters

    for (int i = 0; i <= 100; ++i) {
        // Add some random noise to simulate sensor vibration
        float noise = ((std::rand() % 100) / 100.0f) - 0.5f; 
        float current_altitude = base_altitude + noise;
        
        logFile << i * 10 << "," << current_altitude << "\n";
    }
    
    logFile.close();
    std::cout << "Flight log generated: flight_log.csv\n";
    return 0;
}