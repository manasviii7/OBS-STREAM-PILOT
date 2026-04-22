import 'package:flutter/material.dart';
import '../services/api_service.dart';

class DashboardScreen extends StatefulWidget {
  const DashboardScreen({super.key});

  @override
  State<DashboardScreen> createState() => _DashboardScreenState();
}

class _DashboardScreenState extends State<DashboardScreen> {
  int selectedIndex = 0;
  List<String> logs = [];
  List<String> scenes = [];
  double volume = 50;
  bool isMuted = false;

  final sections = ["Dashboard", "Recording", "Streaming", "Scenes", "Audio", "Camera"];

  void log(String text) {
    setState(() => logs.insert(0, text));
  }

  @override
  void initState() {
    super.initState();
    loadScenes();
  }

  Future<void> loadScenes() async {
    final data = await ApiService.getScenes();
    setState(() => scenes = data);
  }

  // ---------------- ICONS ----------------

  IconData getIcon(int i) {
    switch (i) {
      case 0:
        return Icons.dashboard;
      case 1:
        return Icons.videocam;
      case 2:
        return Icons.wifi;
      case 3:
        return Icons.movie;
      case 4:
        return Icons.volume_up;
      case 5:
        return Icons.camera_alt;
      default:
        return Icons.circle;
    }
  }

  // ---------------- BUTTON ----------------

  Widget actionButton(String text, VoidCallback onTap) {
    return ElevatedButton(
      onPressed: onTap,
      style: ElevatedButton.styleFrom(
        backgroundColor: const Color(0xFF7B2D2D),
        padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 12),
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
      ),
      child: Text(
        text,
        style: const TextStyle(color: Colors.white), // ✅ FIXED
      ),
    );
  }

  // ---------------- CARD ----------------

  Widget card(String title, IconData icon, List<Widget> children) {
    return Container(
      padding: const EdgeInsets.all(20),
      decoration: BoxDecoration(
        color: const Color(0xFFF5EDE4),
        borderRadius: BorderRadius.circular(20),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              Icon(icon, color: const Color(0xFF5A2E2E)), // slightly darker
              const SizedBox(width: 10),
              Text(
                title,
                style: const TextStyle(
                  fontSize: 18,
                  fontWeight: FontWeight.bold,
                  color: Color(0xFF3E2723), // ✅ FIXED TEXT COLOR
                ),
              ),
            ],
          ),
          const SizedBox(height: 15),
          Wrap(spacing: 10, runSpacing: 10, children: children),
        ],
      ),
    );
  }

  // ---------------- CARDS ----------------

  Widget recordingCard() {
    return card("Recording", Icons.videocam, [
      actionButton("Start", () async {
        await ApiService.startRecording();
        log("Recording Started");
      }),
      actionButton("Stop", () async {
        await ApiService.stopRecording();
        log("Recording Stopped");
      }),
      actionButton("Pause", () async {
        await ApiService.pauseRecording();
        log("Recording Paused");
      }),
      actionButton("Resume", () async {
        await ApiService.resumeRecording();
        log("Recording Resumed");
      }),
    ]);
  }

  Widget streamingCard() {
    return card("Streaming", Icons.wifi, [
      actionButton("Start", () async {
        await ApiService.startStream();
        log("Streaming Started");
      }),
      actionButton("Stop", () async {
        await ApiService.stopStream();
        log("Streaming Stopped");
      }),
    ]);
  }

  Widget scenesCard() {
    return card("Scenes", Icons.movie, [
      ...scenes.map((s) => actionButton(s, () async {
            await ApiService.switchScene(s);
            log("Switched to $s");
          })),
      actionButton("Refresh", () async {
        await loadScenes();
        log("Scenes refreshed");
      }),
    ]);
  }

  Widget audioCard() {
    return card("Audio", Icons.volume_up, [
      Slider(
        value: volume,
        min: 0,
        max: 100,
        activeColor: const Color(0xFF7B2D2D),
        onChanged: (v) async {
          setState(() => volume = v);
          await ApiService.setVolume(v);
          log("Volume: ${v.toInt()}");
        },
      ),
      actionButton(isMuted ? "Unmute" : "Mute", () async {
        isMuted = !isMuted;
        setState(() {});
        await ApiService.mute(isMuted);
        log(isMuted ? "Muted" : "Unmuted");
      }),
    ]);
  }

  Widget cameraCard() {
    return card("Camera", Icons.camera_alt, [
      actionButton("Add Camera", () async {
        if (scenes.isEmpty) {
          log("No scenes available");
          return;
        }
        await ApiService.addCamera(scenes.first, "Camera");
        log("Camera added");
      }),
    ]);
  }

  // ---------------- CONTENT SWITCH ----------------

  Widget getContent() {
    switch (selectedIndex) {
      case 0:
        return GridView.count(
          crossAxisCount: 2,
          padding: const EdgeInsets.all(20),
          crossAxisSpacing: 20,
          mainAxisSpacing: 20,
          children: [
            recordingCard(),
            streamingCard(),
            scenesCard(),
            audioCard(),
            cameraCard(),
          ],
        );

      case 1:
        return Center(child: recordingCard());

      case 2:
        return Center(child: streamingCard());

      case 3:
        return Center(child: scenesCard());

      case 4:
        return Center(child: audioCard());

      case 5:
        return Center(child: cameraCard());

      default:
        return Container();
    }
  }

  // ---------------- SIDEBAR ----------------

  Widget sidebarItem(String title, int index) {
    bool active = selectedIndex == index;

    return AnimatedContainer(
      duration: const Duration(milliseconds: 250),
      margin: const EdgeInsets.symmetric(vertical: 6, horizontal: 10),
      decoration: BoxDecoration(
        color: active ? Colors.white.withOpacity(0.2) : Colors.transparent,
        borderRadius: BorderRadius.circular(12),
      ),
      child: ListTile(
        leading: Icon(getIcon(index),
            color: active ? Colors.white : Colors.white70),
        title: Text(
          title,
          style: TextStyle(
            color: active ? Colors.white : Colors.white70,
            fontWeight: FontWeight.bold,
          ),
        ),
        onTap: () => setState(() => selectedIndex = index),
      ),
    );
  }

  // ---------------- UI ----------------

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: Row(
        children: [
          // SIDEBAR
          Container(
            width: 220,
            color: const Color(0xFF5A2E2E),
            child: Column(
              children: [
                const SizedBox(height: 40),
                const Text("OBS PILOT",
                    style: TextStyle(
                        color: Colors.white,
                        fontSize: 20,
                        fontWeight: FontWeight.bold)),
                const SizedBox(height: 30),
                ...List.generate(sections.length,
                    (i) => sidebarItem(sections[i], i)),
              ],
            ),
          ),

          // MAIN
          Expanded(
            child: Container(
              decoration: const BoxDecoration(
                gradient: LinearGradient(
                  colors: [Color(0xFF7B2D2D), Color(0xFFD9A5A5)],
                ),
              ),
              child: SafeArea(
                child: Column(
                  children: [
                    Expanded(child: getContent()),
                    logPanel(),
                  ],
                ),
              ),
            ),
          ),
        ],
      ),
    );
  }

  // ---------------- LOG PANEL ----------------

  Widget logPanel() {
    return Container(
      height: 140,
      margin: const EdgeInsets.all(10),
      padding: const EdgeInsets.all(10),
      decoration: BoxDecoration(
        color: Colors.black,
        borderRadius: BorderRadius.circular(15),
      ),
      child: ListView(
        children: logs
            .map((e) => Text(e, style: const TextStyle(color: Colors.green)))
            .toList(),
      ),
    );
  }
}