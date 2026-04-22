import 'dart:convert';
import 'package:http/http.dart' as http;

class ApiService {
  static String baseUrl = "http://10.20.63.139:5500";

  static Future<bool> connect(
      String host, String port, String password) async {
    try {
      final res = await http.post(
        Uri.parse("$baseUrl/connect"),
        headers: {"Content-Type": "application/json"},
        body: jsonEncode({
          "host": host,
          "port": int.parse(port),
          "password": password,
        }),
      );

      final data = jsonDecode(res.body);
      return data["success"] == true;
    } catch (e) {
      print("CONNECT ERROR: $e");
      return false;
    }
  }

  static Future<void> startRecording() async =>
      await http.get(Uri.parse("$baseUrl/start_recording"));

  static Future<void> stopRecording() async =>
      await http.get(Uri.parse("$baseUrl/stop_recording"));

  static Future<void> pauseRecording() async =>
      await http.get(Uri.parse("$baseUrl/pause_recording"));

  static Future<void> resumeRecording() async =>
      await http.get(Uri.parse("$baseUrl/resume_recording"));

  static Future<void> startStream() async =>
      await http.get(Uri.parse("$baseUrl/start_stream"));

  static Future<void> stopStream() async =>
      await http.get(Uri.parse("$baseUrl/stop_stream"));

  static Future<List<String>> getScenes() async {
    final res = await http.get(Uri.parse("$baseUrl/list_scenes"));
    final data = jsonDecode(res.body);

    if (data["success"] == true) {
      return List<String>.from(data["data"]);
    }
    return [];
  }

  static Future<void> switchScene(String scene) async {
    await http.post(
      Uri.parse("$baseUrl/switch_scene"),
      headers: {"Content-Type": "application/json"},
      body: jsonEncode({"scene": scene}),
    );
  }

  static Future<void> createScene(String scene) async {
    await http.post(
      Uri.parse("$baseUrl/create_scene"),
      headers: {"Content-Type": "application/json"},
      body: jsonEncode({"scene": scene}),
    );
  }

  static Future<void> deleteScene(String scene) async {
    await http.post(
      Uri.parse("$baseUrl/delete_scene"),
      headers: {"Content-Type": "application/json"},
      body: jsonEncode({"scene": scene}),
    );
  }

  static Future<void> setVolume(double volume) async {
    await http.post(
      Uri.parse("$baseUrl/set_volume"),
      headers: {"Content-Type": "application/json"},
      body: jsonEncode({
        "source": "Mic/Aux",
        "volume": volume,
      }),
    );
  }

  static Future<void> mute(bool state) async {
    await http.post(
      Uri.parse("$baseUrl/mute"),
      headers: {"Content-Type": "application/json"},
      body: jsonEncode({
        "source": "Mic/Aux",
        "mute": state,
      }),
    );
  }

  static Future<void> addCamera(String scene, String name) async {
    await http.post(
      Uri.parse("$baseUrl/add_camera"),
      headers: {"Content-Type": "application/json"},
      body: jsonEncode({
        "scene": scene,
        "name": name,
      }),
    );
  }
}