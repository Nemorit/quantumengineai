#!/usr/bin/env python3
"""
ADAPTIVE QUANTUM WAVE PROPULSION (AQWP) SIMULATOR
Hybrid Ramjet with Microwave Plasma & Piezoelectric Acoustic Enhancement

Author: Fatih Bilgiç & Claude Opus
Date: 2025-09-02
Version: 1.0
"""

import numpy as np
import matplotlib.pyplot as plt
import time
from dataclasses import dataclass
from typing import Dict, List, Tuple
import json
import os

# ============================================================================
# PHYSICS MODELS
# ============================================================================

class RamjetPhysics:
    def __init__(self):
        self.gamma = 1.4  # Heat ratio (air)
        self.R = 287      # Gas constant (J/kg·K)
        self.cp = 1005    # Specific heat (J/kg·K)
        
    def thrust_equation(self, mass_flow, exit_velocity, inlet_velocity):
        """Basic thrust equation: F = ṁ(Ve - V0)"""
        return mass_flow * (exit_velocity - inlet_velocity)
    
    def ramjet_efficiency(self, thrust, velocity, fuel_flow, heating_value=43e6):
        """Ramjet propulsive efficiency: η = (F * V) / (ṁf * LHV)"""
        if fuel_flow <= 0:
            return 0
        return (thrust * velocity) / (fuel_flow * heating_value)
    
    def mach_number(self, velocity, temperature):
        """Mach number: M = V / a, where a = √(γRT)"""
        sound_speed = np.sqrt(self.gamma * self.R * temperature)
        return velocity / sound_speed if sound_speed > 0 else 0

class MicrowavePlasmaPhysics:
    def __init__(self):
        self.k_boltzmann = 1.38e-23    # Boltzmann constant (J/K)
        self.e_charge = 1.602e-19      # Electron charge (C)
        
    def microwave_absorption(self, frequency, power, gas_density):
        """Microwave absorption and plasma power"""
        if frequency == 2.45e9:  # 2.45 GHz (ISM band)
            coupling_efficiency = 0.6
        else:
            coupling_efficiency = 0.4
            
        cross_section = 2.45e-21  # m²
        absorbed_power = power * coupling_efficiency * cross_section * gas_density
        return absorbed_power
    
    def plasma_pressure_boost(self, plasma_density, plasma_temp):
        """Plasma pressure increase: ΔP = n_e * k_B * T_e"""
        if plasma_density <= 0 or plasma_temp <= 0:
            return 0
        pressure_boost = plasma_density * self.k_boltzmann * plasma_temp
        return pressure_boost

class PiezoelectricAcoustics:
    def __init__(self):
        self.air_density = 1.225    # kg/m³
        self.sound_speed = 343      # m/s
        self.air_viscosity = 1.81e-5  # Pa·s
        
    def acoustic_pressure_amplitude(self, voltage, frequency, area=0.001):
        """Acoustic pressure amplitude from piezo"""
        d33 = 300e-12  # m/V (piezo constant)
        electric_field = voltage / 0.001  # V/m
        force = d33 * voltage * electric_field * area
        
        angular_freq = 2 * np.pi * frequency
        pressure = (force * angular_freq) / (area * self.sound_speed * self.air_density)
        return pressure
    
    def acoustic_streaming_velocity(self, pressure_amplitude, frequency):
        """Acoustic streaming velocity"""
        angular_freq = 2 * np.pi * frequency
        velocity = (pressure_amplitude**2 / 
                   (2 * self.air_density * self.sound_speed * 
                    angular_freq * self.air_viscosity))
        return velocity

# ============================================================================
# SIMPLIFIED AI CONTROLLER (without TensorFlow dependency)
# ============================================================================

class SimpleAIController:
    def __init__(self):
        self.learning_rate = 0.01
        self.weights = np.random.randn(10, 4) * 0.1  # 10 inputs, 4 outputs
        self.biases = np.zeros(4)
        self.memory = []
        
    def sigmoid(self, x):
        """Sigmoid activation function"""
        return 1 / (1 + np.exp(-np.clip(x, -500, 500)))
    
    def predict_controls(self, sensor_data):
        """Simple neural network prediction"""
        # Normalize inputs
        inputs = np.array([
            sensor_data['pressure'] / 200000,
            sensor_data['temperature'] / 2000,
            sensor_data['flow_rate'] / 1.0,
            sensor_data['plasma_density'] / 1e15,
            sensor_data['acoustic_amplitude'] / 1000,
            sensor_data.get('target_thrust', 2000) / 10000,
            sensor_data.get('altitude', 0) / 10000,
            sensor_data.get('velocity', 100) / 500,
            sensor_data.get('fuel_flow', 0.01) / 0.1,
            sensor_data.get('chamber_area', 1.0) / 2.0
        ])
        
        # Forward pass
        hidden = np.dot(inputs, self.weights) + self.biases
        outputs = self.sigmoid(hidden)
        
        # Denormalize outputs
        controls = [
            outputs[0] * 2000,      # microwave_power (0-2000W)
            outputs[1] * 80000 + 20000,  # piezo_frequency (20-100kHz)  
            outputs[2] * 1.0 + 0.5,      # chamber_area_ratio (0.5-1.5)
            outputs[3] * 0.099 + 0.001   # fuel_flow (0.001-0.1 kg/s)
        ]
        
        return controls, 0.8  # Fixed confidence for simplicity

class MultiObjectiveOptimizer:
    def __init__(self):
        self.ramjet = RamjetPhysics()
        self.plasma = MicrowavePlasmaPhysics() 
        self.acoustic = PiezoelectricAcoustics()
        
    def objective_function(self, controls, sensor_data, target_thrust):
        """Multi-objective optimization function"""
        microwave_power, piezo_freq, chamber_area, fuel_flow = controls
        
        # Quick performance simulation
        performance = self.simulate_performance(controls, sensor_data)
        
        # Objectives
        thrust_error = abs(performance['thrust'] - target_thrust) / max(target_thrust, 1)
        fuel_efficiency = performance['thrust'] / max(fuel_flow * 43e6, 1e-6)
        thermal_safety = self.calculate_thermal_safety(microwave_power, performance['temperature'])
        
        # Weighted sum (to minimize)
        objective = (1.0 * thrust_error + 
                    0.7 * (1.0 / max(fuel_efficiency, 1e-6)) + 
                    1.5 * (1.0 - thermal_safety))
        
        return objective
    
    def simulate_performance(self, controls, sensor_data):
        """Fast performance simulation"""
        microwave_power, piezo_freq, chamber_area, fuel_flow = controls
        
        # Plasma effect
        plasma_density = microwave_power * 1e12  # Approximate
        plasma_temp = 3000  # K
        plasma_boost = self.plasma.plasma_pressure_boost(plasma_density, plasma_temp)
        
        # Acoustic effect  
        acoustic_pressure = self.acoustic.acoustic_pressure_amplitude(100, piezo_freq)
        
        # Total pressure boost
        pressure_boost = plasma_boost + acoustic_pressure
        
        # Thrust calculation (simplified)
        base_thrust = fuel_flow * 50000  # N
        boosted_thrust = base_thrust * (1 + pressure_boost / 100000)
        
        # Temperature rise
        temperature_rise = microwave_power * 0.1  # K/W
        
        return {
            'thrust': boosted_thrust,
            'temperature': sensor_data.get('temperature', 300) + temperature_rise,
            'pressure': sensor_data.get('pressure', 101325) + pressure_boost,
            'efficiency': boosted_thrust / max(fuel_flow * 43e6, 1e-6)
        }
    
    def calculate_thermal_safety(self, microwave_power, temperature):
        """Thermal safety score (0-1)"""
        max_safe_temp = 1800  # K
        temp_safety = max(0, 1 - (temperature - 300) / (max_safe_temp - 300))
        
        max_safe_power = 2000  # W
        power_safety = max(0, 1 - microwave_power / max_safe_power)
        
        return min(temp_safety, power_safety)
    
    def optimize(self, sensor_data, target_thrust):
        """Simple gradient-free optimization"""
        best_controls = [1000, 50000, 1.0, 0.05]  # Initial guess
        best_score = float('inf')
        
        # Random search with local refinement
        for _ in range(100):
            # Random perturbation
            test_controls = [
                max(0, min(2000, best_controls[0] + np.random.normal(0, 200))),
                max(20000, min(100000, best_controls[1] + np.random.normal(0, 10000))),
                max(0.5, min(1.5, best_controls[2] + np.random.normal(0, 0.1))),
                max(0.001, min(0.1, best_controls[3] + np.random.normal(0, 0.01)))
            ]
            
            score = self.objective_function(test_controls, sensor_data, target_thrust)
            
            if score < best_score:
                best_score = score
                best_controls = test_controls
        
        return best_controls, best_score

# ============================================================================
# SYSTEM DYNAMICS
# ============================================================================

class SystemDynamics:
    def __init__(self):
        self.ramjet = RamjetPhysics()
        self.plasma = MicrowavePlasmaPhysics()
        self.acoustic = PiezoelectricAcoustics()
        
    def state_equations(self, state, controls, external_conditions):
        """System state equations - differential equation system"""
        pressure, temperature, flow_rate, plasma_density, acoustic_amp = state
        microwave_power, piezo_voltage, chamber_area, fuel_flow = controls
        
        # External conditions
        ambient_pressure = external_conditions.get('pressure', 101325)
        ambient_temperature = external_conditions.get('temperature', 300)
        
        # Pressure change rate
        combustion_pressure = fuel_flow * 5e6  # Pa/s
        plasma_pressure = microwave_power * 10  # Pa/s  
        acoustic_pressure = piezo_voltage * 1000  # Pa/s
        
        # Outflow (choked flow approximation)
        if pressure > ambient_pressure:
            mass_outflow = pressure * chamber_area * 0.001  # Simplified
            pressure_outflow = mass_outflow * 1000
        else:
            pressure_outflow = 0
            
        dp_dt = combustion_pressure + plasma_pressure + acoustic_pressure - pressure_outflow
        
        # Temperature change rate
        combustion_heat = fuel_flow * 43e6 / max(flow_rate * 1005, 1)  # K/s
        microwave_heat = microwave_power * 0.8 / max(flow_rate * 1005, 1)  # K/s
        convection_loss = 0.01 * (temperature - ambient_temperature)  # K/s
        
        dt_dt = combustion_heat + microwave_heat - convection_loss
        
        # Flow rate change
        pressure_diff = pressure - ambient_pressure
        flow_resistance = 1000  # Pa·s/kg
        dflow_dt = pressure_diff / flow_resistance
        
        # Plasma density change
        gas_density = pressure / (self.ramjet.R * temperature) * 6.022e23 / 0.029
        ionization_rate = max(0, microwave_power * 1e9)  # Simplified
        recombination_rate = plasma_density**2 * 1e-13
        dplasma_dt = ionization_rate - recombination_rate
        
        # Acoustic amplitude change
        piezo_drive = piezo_voltage * 0.001
        acoustic_damping = acoustic_amp * 10
        dacoustic_dt = piezo_drive - acoustic_damping
        
        return [dp_dt, dt_dt, dflow_dt, dplasma_dt, dacoustic_dt]
    
    def integrate_step(self, state, controls, external_conditions, dt=0.001):
        """4th order Runge-Kutta integration"""
        k1 = np.array(self.state_equations(state, controls, external_conditions))
        k2 = np.array(self.state_equations(state + dt/2 * k1, controls, external_conditions))
        k3 = np.array(self.state_equations(state + dt/2 * k2, controls, external_conditions))
        k4 = np.array(self.state_equations(state + dt * k3, controls, external_conditions))
        
        new_state = state + dt/6 * (k1 + 2*k2 + 2*k3 + k4)
        
        # Physical limits
        new_state[0] = max(50000, new_state[0])    # Min pressure: 0.5 atm
        new_state[1] = max(250, min(2000, new_state[1]))  # Temperature limits
        new_state[2] = max(0.001, new_state[2])    # Min flow rate
        new_state[3] = max(0, new_state[3])        # Min plasma density
        new_state[4] = max(0, new_state[4])        # Min acoustic amplitude
        
        return new_state

# ============================================================================
# PERFORMANCE CALCULATOR
# ============================================================================

class PerformanceCalculator:
    def __init__(self):
        self.ramjet = RamjetPhysics()
        
    def calculate_thrust(self, state, controls, flight_conditions):
        """Net thrust calculation"""
        pressure, temperature, flow_rate, plasma_density, acoustic_amp = state
        microwave_power, piezo_freq, chamber_area, fuel_flow = controls
        
        # Exit velocity calculation
        exit_temperature = temperature * 0.85  # Cooling in nozzle
        exit_velocity = np.sqrt(2 * 1005 * max(0, temperature - exit_temperature))
        
        # Inlet velocity
        inlet_velocity = flight_conditions.get('velocity', 100)  # m/s
        
        # Base thrust
        base_thrust = self.ramjet.thrust_equation(flow_rate, exit_velocity, inlet_velocity)
        
        # Plasma contribution (5-15%)
        plasma_boost = 1 + (plasma_density * 1e-12) * 0.15
        
        # Acoustic contribution (2-8%)
        acoustic_boost = 1 + (acoustic_amp * 0.001) * 0.08
        
        total_thrust = base_thrust * plasma_boost * acoustic_boost
        return max(0, total_thrust)
    
    def calculate_efficiency(self, thrust, fuel_flow, flight_velocity):
        """Propulsive efficiency"""
        if fuel_flow <= 0:
            return 0
            
        fuel_power = fuel_flow * 43e6  # W
        thrust_power = thrust * flight_velocity  # W
        
        efficiency = thrust_power / fuel_power
        return min(1.0, efficiency)
    
    def calculate_specific_impulse(self, thrust, fuel_flow):
        """Specific impulse (seconds)"""
        g0 = 9.81  # m/s²
        if fuel_flow <= 0:
            return 0
        return thrust / (fuel_flow * g0)

# ============================================================================
# MAIN SIMULATOR
# ============================================================================

@dataclass
class SimulationResults:
    time: List[float]
    state: List[List[float]]
    controls: List[List[float]]
    performance: List[Dict[str, float]]
    external_conditions: List[Dict[str, float]]

class HybridRamjetSimulator:
    def __init__(self):
        self.dynamics = SystemDynamics()
        self.ai_controller = SimpleAIController()
        self.optimizer = MultiObjectiveOptimizer()
        self.performance_calc = PerformanceCalculator()
        
        # Simulation parameters
        self.dt = 0.01  # 10ms time step
        self.time = 0
        self.max_time = 30  # 30 second simulation
        
        # Initial state: [pressure, temperature, flow_rate, plasma_density, acoustic_amplitude]
        self.current_state = np.array([101325, 300, 0.1, 0, 0])
        
        # Data storage
        self.results = SimulationResults([], [], [], [], [])
        
    def get_flight_conditions(self, time):
        """Flight profile conditions"""
        if time < 5:  # Startup
            return {
                'altitude': time * 20,  # m
                'velocity': time * 40,   # m/s
                'pressure': 101325 - time * 500,  # Pa
                'temperature': 300 - time * 1     # K
            }
        elif time < 15:  # Climb
            return {
                'altitude': 100 + (time-5) * 100,
                'velocity': 200 + (time-5) * 20,
                'pressure': 101325 - 2500 - (time-5) * 1000,
                'temperature': 295 - (time-5) * 2
            }
        else:  # Cruise
            return {
                'altitude': 1100,
                'velocity': 400,
                'pressure': 85000,
                'temperature': 275
            }
    
    def get_target_thrust(self, time):
        """Target thrust profile"""
        if time < 2:
            return 500 + time * 250  # N - gentle startup
        elif time < 8:
            return 1000 + (time-2) * 200  # N - acceleration
        elif time < 20:
            return 2200  # N - climb thrust
        else:
            return 1800  # N - cruise thrust
    
    def state_to_sensor_data(self, state, external_conditions, target_thrust):
        """Convert system state to sensor data format"""
        pressure, temperature, flow_rate, plasma_density, acoustic_amp = state
        
        # Add realistic sensor noise
        noise_pressure = np.random.normal(0, pressure * 0.01)
        noise_temp = np.random.normal(0, temperature * 0.005)
        noise_flow = np.random.normal(0, flow_rate * 0.02)
        
        return {
            'pressure': pressure + noise_pressure,
            'temperature': temperature + noise_temp,
            'flow_rate': flow_rate + noise_flow,
            'plasma_density': plasma_density,
            'acoustic_amplitude': acoustic_amp,
            'target_thrust': target_thrust,
            'altitude': external_conditions['altitude'],
            'velocity': external_conditions['velocity'],
            'ambient_pressure': external_conditions['pressure'],
            'ambient_temperature': external_conditions['temperature']
        }
    
    def run_simulation(self):
        """Main simulation loop"""
        print("🚀 Starting AQWP Hybrid Ramjet Simulation...")
        print("=" * 60)
        
        start_time = time.time()
        step_count = 0
        
        while self.time < self.max_time:
            # Get flight conditions and target
            external_conditions = self.get_flight_conditions(self.time)
            target_thrust = self.get_target_thrust(self.time)
            
            # Create sensor data
            sensor_data = self.state_to_sensor_data(
                self.current_state, external_conditions, target_thrust
            )
            
            # Control system (use AI controller with optimizer backup)
            ai_controls, confidence = self.ai_controller.predict_controls(sensor_data)
            
            if confidence > 0.5:
                controls = ai_controls
                control_mode = "AI"
            else:
                controls, _ = self.optimizer.optimize(sensor_data, target_thrust)
                control_mode = "OPT"
            
            # System dynamics integration
            self.current_state = self.dynamics.integrate_step(
                self.current_state, controls, external_conditions, self.dt
            )
            
            # Calculate performance
            thrust = self.performance_calc.calculate_thrust(
                self.current_state, controls, external_conditions
            )
            efficiency = self.performance_calc.calculate_efficiency(
                thrust, controls[3], external_conditions['velocity']
            )
            isp = self.performance_calc.calculate_specific_impulse(thrust, controls[3])
            
            performance_metrics = {
                'thrust': thrust,
                'efficiency': efficiency,
                'specific_impulse': isp,
                'fuel_flow': controls[3],
                'microwave_power': controls[0],
                'piezo_frequency': controls[1],
                'control_mode': control_mode
            }
            
            # Store data
            self.results.time.append(self.time)
            self.results.state.append(self.current_state.tolist())
            self.results.controls.append(controls)
            self.results.performance.append(performance_metrics)
            self.results.external_conditions.append(external_conditions)
            
            # Progress output (every 2 seconds)
            if step_count % 200 == 0:
                print(f"⏱️  Time: {self.time:5.1f}s | "
                      f"Thrust: {thrust:6.0f}N | "
                      f"Temp: {self.current_state[1]:6.0f}K | "
                      f"Eff: {efficiency:5.3f} | "
                      f"Mode: {control_mode}")
            
            # Update time and step
            self.time += self.dt
            step_count += 1
        
        elapsed_time = time.time() - start_time
        print("=" * 60)
        print(f"✅ Simulation completed in {elapsed_time:.2f} seconds")
        print(f"📊 Total steps: {step_count}")
        
        return self.results
    
    def save_results(self, filename="aqwp_simulation_results.json"):
        """Save simulation results to JSON file"""
        results_dict = {
            'simulation_info': {
                'total_time': self.max_time,
                'time_step': self.dt,
                'total_steps': len(self.results.time)
            },
            'time': self.results.time,
            'state': self.results.state,
            'controls': self.results.controls,
            'performance': self.results.performance,
            'external_conditions': self.results.external_conditions
        }
        
        filepath = f"/root/quantumengineai/{filename}"
        with open(filepath, 'w') as f:
            json.dump(results_dict, f, indent=2)
        
        print(f"💾 Results saved to: {filepath}")
        return filepath

# ============================================================================
# VISUALIZATION & ANALYSIS
# ============================================================================

class SimulationVisualizer:
    def __init__(self, results: SimulationResults):
        self.results = results
        
    def create_plots(self):
        """Create comprehensive simulation plots"""
        fig, axes = plt.subplots(3, 3, figsize=(18, 12))
        fig.suptitle('AQWP Hybrid Ramjet Simulation Results', fontsize=16, fontweight='bold')
        
        time = np.array(self.results.time)
        
        # Extract data arrays
        thrust = [p['thrust'] for p in self.results.performance]
        efficiency = [p['efficiency'] for p in self.results.performance]
        temperature = [s[1] for s in self.results.state]
        pressure = [s[0] for s in self.results.state]
        microwave_power = [p['microwave_power'] for p in self.results.performance]
        piezo_freq = [p['piezo_frequency'] for p in self.results.performance]
        altitude = [ext['altitude'] for ext in self.results.external_conditions]
        velocity = [ext['velocity'] for ext in self.results.external_conditions]
        fuel_flow = [p['fuel_flow'] for p in self.results.performance]
        
        # Plot 1: Thrust vs Time
        axes[0,0].plot(time, thrust, 'b-', linewidth=2, label='Actual Thrust')
        target_thrust = [self.get_target_thrust_for_plot(t) for t in time]
        axes[0,0].plot(time, target_thrust, 'r--', linewidth=1, label='Target Thrust')
        axes[0,0].set_title('Thrust Performance')
        axes[0,0].set_xlabel('Time (s)')
        axes[0,0].set_ylabel('Thrust (N)')
        axes[0,0].legend()
        axes[0,0].grid(True)
        
        # Plot 2: Efficiency vs Time
        axes[0,1].plot(time, efficiency, 'g-', linewidth=2)
        axes[0,1].set_title('Propulsive Efficiency')
        axes[0,1].set_xlabel('Time (s)')
        axes[0,1].set_ylabel('Efficiency')
        axes[0,1].grid(True)
        
        # Plot 3: Temperature vs Time
        axes[0,2].plot(time, temperature, 'r-', linewidth=2)
        axes[0,2].set_title('Chamber Temperature')
        axes[0,2].set_xlabel('Time (s)')
        axes[0,2].set_ylabel('Temperature (K)')
        axes[0,2].grid(True)
        
        # Plot 4: Pressure vs Time
        axes[1,0].plot(time, np.array(pressure)/1000, 'c-', linewidth=2)
        axes[1,0].set_title('Chamber Pressure')
        axes[1,0].set_xlabel('Time (s)')
        axes[1,0].set_ylabel('Pressure (kPa)')
        axes[1,0].grid(True)
        
        # Plot 5: Microwave Power vs Time
        axes[1,1].plot(time, np.array(microwave_power)/1000, 'm-', linewidth=2)
        axes[1,1].set_title('Microwave Power')
        axes[1,1].set_xlabel('Time (s)')
        axes[1,1].set_ylabel('Power (kW)')
        axes[1,1].grid(True)
        
        # Plot 6: Piezo Frequency vs Time
        axes[1,2].plot(time, np.array(piezo_freq)/1000, 'orange', linewidth=2)
        axes[1,2].set_title('Piezoelectric Frequency')
        axes[1,2].set_xlabel('Time (s)')
        axes[1,2].set_ylabel('Frequency (kHz)')
        axes[1,2].grid(True)
        
        # Plot 7: Flight Profile
        ax7_alt = axes[2,0]
        ax7_vel = ax7_alt.twinx()
        line1 = ax7_alt.plot(time, altitude, 'b-', linewidth=2, label='Altitude')
        line2 = ax7_vel.plot(time, velocity, 'r-', linewidth=2, label='Velocity')
        ax7_alt.set_xlabel('Time (s)')
        ax7_alt.set_ylabel('Altitude (m)', color='b')
        ax7_vel.set_ylabel('Velocity (m/s)', color='r')
        ax7_alt.set_title('Flight Profile')
        lines = line1 + line2
        labels = [l.get_label() for l in lines]
        ax7_alt.legend(lines, labels, loc='upper left')
        ax7_alt.grid(True)
        
        # Plot 8: Fuel Flow vs Time
        axes[2,1].plot(time, np.array(fuel_flow)*1000, 'brown', linewidth=2)
        axes[2,1].set_title('Fuel Flow Rate')
        axes[2,1].set_xlabel('Time (s)')
        axes[2,1].set_ylabel('Fuel Flow (g/s)')
        axes[2,1].grid(True)
        
        # Plot 9: Thrust-to-Weight Ratio
        system_mass = 50  # kg (estimated)
        twr = np.array(thrust) / (system_mass * 9.81)
        axes[2,2].plot(time, twr, 'purple', linewidth=2)
        axes[2,2].set_title('Thrust-to-Weight Ratio')
        axes[2,2].set_xlabel('Time (s)')
        axes[2,2].set_ylabel('T/W Ratio')
        axes[2,2].grid(True)
        
        plt.tight_layout()
        
        # Save plot
        plot_path = "/root/quantumengineai/simulation_plots.png"
        plt.savefig(plot_path, dpi=300, bbox_inches='tight')
        print(f"📊 Plots saved to: {plot_path}")
        
        return fig
    
    def get_target_thrust_for_plot(self, time):
        """Get target thrust for plotting"""
        if time < 2:
            return 500 + time * 250
        elif time < 8:
            return 1000 + (time-2) * 200
        elif time < 20:
            return 2200
        else:
            return 1800
    
    def print_summary(self):
        """Print simulation summary statistics"""
        thrust = [p['thrust'] for p in self.results.performance]
        efficiency = [p['efficiency'] for p in self.results.performance]
        temperature = [s[1] for s in self.results.state]
        fuel_flow = [p['fuel_flow'] for p in self.results.performance]
        
        print("\n" + "="*60)
        print("📈 SIMULATION SUMMARY STATISTICS")
        print("="*60)
        print(f"⏱️  Simulation Duration:     {max(self.results.time):.1f} seconds")
        print(f"🚀 Average Thrust:          {np.mean(thrust):.1f} N")
        print(f"🔝 Maximum Thrust:          {np.max(thrust):.1f} N")
        print(f"⚡ Average Efficiency:      {np.mean(efficiency):.3f}")
        print(f"🌡️  Average Temperature:     {np.mean(temperature):.1f} K")
        print(f"🔥 Maximum Temperature:     {np.max(temperature):.1f} K")
        print(f"⛽ Average Fuel Flow:       {np.mean(fuel_flow)*1000:.1f} g/s")
        print(f"💨 Total Fuel Consumed:     {np.sum(fuel_flow) * 0.01:.3f} kg")
        print("="*60)

# ============================================================================
# MAIN EXECUTION
# ============================================================================

def main():
    """Main execution function"""
    print("🚀 ADAPTIVE QUANTUM WAVE PROPULSION (AQWP) SIMULATOR")
    print("=" * 60)
    print("Hybrid Ramjet with Microwave Plasma & Piezoelectric Enhancement")
    print("Author: Fatih Bilgiç & Claude Opus")
    print("Date: 2025-09-02")
    print("=" * 60)
    
    # Create and run simulation
    simulator = HybridRamjetSimulator()
    results = simulator.run_simulation()
    
    # Save results
    results_file = simulator.save_results()
    
    # Create visualizations
    visualizer = SimulationVisualizer(results)
    
    try:
        # Create plots (may fail if matplotlib not available)
        visualizer.create_plots()
        plt.show()
    except Exception as e:
        print(f"⚠️  Plotting failed: {e}")
        print("📊 Data saved but plots could not be generated")
    
    # Print summary
    visualizer.print_summary()
    
    print(f"\n✅ Simulation complete! Results saved to:")
    print(f"📄 Data: {results_file}")
    print(f"📊 Plots: /root/quantumengineai/simulation_plots.png")

if __name__ == "__main__":
    main()