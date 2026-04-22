import 'package:flutter/material.dart';
import 'screens/connection_screen.dart';

void main() {
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: "OBS Pilot",
      debugShowCheckedModeBanner: false,

      // 🔥 GLOBAL THEME
      theme: ThemeData(
        fontFamily: "Poppins",

        // Primary colors (matches your UI)
        primaryColor: const Color(0xFF7B2D2D),

        colorScheme: ColorScheme.fromSeed(
          seedColor: const Color(0xFF7B2D2D),
        ),

        scaffoldBackgroundColor: const Color(0xFFF5EDE4),

        // 🔹 BUTTON STYLE (applies everywhere)
        elevatedButtonTheme: ElevatedButtonThemeData(
          style: ElevatedButton.styleFrom(
            backgroundColor: const Color(0xFF7B2D2D),
            foregroundColor: Colors.white,
            shape: RoundedRectangleBorder(
              borderRadius: BorderRadius.circular(14),
            ),
            padding: const EdgeInsets.symmetric(vertical: 14, horizontal: 18),
            textStyle: const TextStyle(
              fontWeight: FontWeight.bold,
              letterSpacing: 0.5,
            ),
          ),
        ),

        // 🔹 INPUT FIELD STYLE
        inputDecorationTheme: InputDecorationTheme(
          filled: true,
          fillColor: const Color(0xFFF5EDE4),
          border: OutlineInputBorder(
            borderRadius: BorderRadius.circular(14),
            borderSide: BorderSide.none,
          ),
        ),

        // 🔹 TEXT STYLE
        textTheme: const TextTheme(
          bodyMedium: TextStyle(color: Color(0xFF3E2723)),
          bodyLarge: TextStyle(color: Color(0xFF3E2723)),
        ),
      ),

      // 🚀 START SCREEN
      home: const ConnectionScreen(),
    );
  }
}