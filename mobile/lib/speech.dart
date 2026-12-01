// The phone's voice (text-to-speech) and ears (speech-to-text), set to British English.
//
// 📘 LEARN:
// - A class with `static` members works like a module: Speech.say('hello') from anywhere.
// - `Completer` turns a callback (onResult) into a Future we can `await`.
import 'dart:async';

import 'package:flutter_tts/flutter_tts.dart';
import 'package:speech_to_text/speech_recognition_result.dart';
import 'package:speech_to_text/speech_to_text.dart';

class Heard {
  final String text;
  final double? confidence;
  Heard(this.text, this.confidence);
}

class Speech {
  static final FlutterTts _tts = FlutterTts();
  static final SpeechToText _stt = SpeechToText();
  static bool _ttsReady = false;
  static bool? _sttReady;

  /// speed and pitch come from the learner's Talk settings (1.0 = normal).
  static Future<void> say(String text, {bool slow = false, double speed = 1.0, double pitch = 1.0}) async {
    if (!_ttsReady) {
      await _tts.setLanguage('en-GB');
      await _tts.awaitSpeakCompletion(true);
      _ttsReady = true;
    }
    await _tts.setSpeechRate((slow ? 0.25 : 0.45) * speed); // Android: 0.5 is normal speed
    await _tts.setPitch(pitch);
    await _tts.stop();
    await _tts.speak(text);
  }

  /// Why the last listen gave nothing (shown to the learner), or null.
  static String? lastProblem;
  static String? _locale;
  static void Function(String status)? _onStatus;
  static void Function(String error)? _onError;

  /// Can this phone listen? (asks for microphone permission the first time)
  static Future<bool> canListen() async {
    if (_sttReady != true) {
      _sttReady = await _stt.initialize(
        onError: (e) => _onError?.call(e.errorMsg),
        onStatus: (s) => _onStatus?.call(s),
      );
    }
    if (_sttReady == true && _locale == null) {
      // Use a British voice if the phone has one, otherwise any English, otherwise the phone's own.
      final ids = (await _stt.locales()).map((l) => l.localeId).toList();
      String? pick(bool Function(String) ok) => ids.where(ok).cast<String?>().firstWhere((_) => true, orElse: () => null);
      _locale = pick((id) => id.replaceAll('-', '_').toLowerCase() == 'en_gb') ??
          pick((id) => id.toLowerCase().startsWith('en')) ??
          '';
    }
    return _sttReady == true;
  }

  /// Listen until the learner taps stop, and return everything they said (or null: [lastProblem] says why).
  ///
  /// 📘 LEARN: phones stop listening by themselves after a short pause. Learners need time to think,
  /// so when the phone stops we save the words and start listening again, until the learner taps
  /// the stop button (stopListening) or [maxSeconds] pass. All the pieces are joined at the end.
  static const int maxSeconds = 90;
  static bool _stopRequested = false;

  static Future<Heard?> listen({int seconds = 8}) async {
    lastProblem = null;
    if (!await canListen()) {
      lastProblem = 'The microphone is not allowed. Allow it in Settings → Apps → FamilyEnglish → Permissions.';
      return null;
    }
    await _tts.stop(); // the tutor's voice must not talk over the learner
    _stopRequested = false;
    final done = Completer<Heard?>();
    final parts = <String>[];
    String current = '';
    double? confidence;
    bool active = false;
    final started = DateTime.now();

    void finish() {
      if (done.isCompleted) return;
      if (current.trim().isNotEmpty) parts.add(current.trim());
      current = '';
      final words = parts.join(' ').trim();
      if (words.isEmpty) {
        lastProblem ??= "I didn't hear you. Tap the mic, wait for the beep, then speak.";
        done.complete(null);
      } else {
        done.complete(Heard(words, confidence));
      }
    }

    late Future<void> Function() startOnce;

    void segmentEnded() {
      if (!active || done.isCompleted) return;
      active = false;
      if (current.trim().isNotEmpty) {
        parts.add(current.trim());
        current = '';
      }
      final tooLong = DateTime.now().difference(started).inSeconds >= maxSeconds;
      if (_stopRequested || tooLong) {
        finish();
      } else {
        // A pause: keep listening until the learner taps stop.
        Future.delayed(const Duration(milliseconds: 200), () {
          if (done.isCompleted) return;
          if (_stopRequested) {
            finish();
          } else {
            startOnce();
          }
        });
      }
    }

    startOnce = () async {
      current = '';
      active = true;
      try {
        await _stt.listen(
          localeId: (_locale == null || _locale!.isEmpty) ? null : _locale,
          listenFor: const Duration(seconds: maxSeconds),
          pauseFor: const Duration(seconds: 30),
          listenOptions: SpeechListenOptions(
              partialResults: true, cancelOnError: false, listenMode: ListenMode.dictation),
          onResult: (SpeechRecognitionResult r) {
            current = r.recognizedWords;
            if (r.hasConfidenceRating && r.confidence > 0) confidence = r.confidence;
          },
        );
      } catch (_) {
        active = false;
        finish();
      }
    };

    _onStatus = (s) {
      if (s == 'done' || s == 'notListening') segmentEnded();
    };
    _onError = (e) {
      if (e.contains('network')) {
        lastProblem = 'Listening needs the internet on this phone. Check your connection.';
        _stopRequested = true;
      } else if (e.contains('permission')) {
        lastProblem = 'The microphone is not allowed. Allow it in Settings → Apps → FamilyEnglish → Permissions.';
        _stopRequested = true;
      }
      segmentEnded(); // "no match" or "speech timeout" are just pauses: keep listening
    };

    await startOnce();
    // Safety net: never wait forever.
    return done.future.timeout(const Duration(seconds: maxSeconds + 10), onTimeout: () async {
      _stopRequested = true;
      await _stt.stop();
      finish();
      return done.future;
    });
  }

  /// The learner tapped stop: finish and use everything heard so far.
  static Future<void> stopListening() async {
    _stopRequested = true;
    await _stt.stop();
  }
}
