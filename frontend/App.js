import React, { useState, useEffect } from 'react';
import { 
  SafeAreaView, 
  StyleSheet, 
  Text, 
  TextInput, 
  TouchableOpacity, 
  ScrollView, 
  View, 
  FlatList, 
  Platform,
} from 'react-native';

const API_URL = Platform.OS === 'android' ? 'http://10.0.2.2:8000' : 'http://localhost:8000';

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#0a0a0f', padding: 16 },
  title: { color: '#ffd700', fontSize: 24, fontWeight: 'bold', marginBottom: 8, textAlign: 'center' },
  subtitle: { color: '#888', fontSize: 14, marginBottom: 20, textAlign: 'center' },
  card: { backgroundColor: '#1a1a2e', borderRadius: 12, padding: 16, marginBottom: 16, borderWidth: 1, borderColor: '#333' },
  input: { backgroundColor: '#000', color: '#fff', padding: 12, borderRadius: 8, marginBottom: 12, borderWidth: 1, borderColor: '#333' },
  button: { backgroundColor: '#ffd700', padding: 14, borderRadius: 8, alignItems: 'center', marginBottom: 16 },
  buttonText: { color: '#000', fontWeight: 'bold', fontSize: 16 },
  message: { color: '#e0e0e0', fontSize: 14, marginBottom: 8, lineHeight: 20 },
  shadowMsg: { color: '#00ff88', fontSize: 14, marginBottom: 8 },
  userMsg: { color: '#ffd700', fontSize: 14, marginBottom: 8 },
  systemMsg: { color: '#ff6b6b', fontSize: 12, fontStyle: 'italic', marginBottom: 8 },
  seatCard: { backgroundColor: '#16213e', borderRadius: 8, padding: 12, marginBottom: 8, borderLeftWidth: 4, borderLeftColor: '#ffd700' },
  seatName: { color: '#ffd700', fontWeight: 'bold' },
  seatRole: { color: '#888', fontSize: 12 },
});

export default function App() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [shadows, setShadows] = useState([]);
  const [connected, setConnected] = useState(false);
  const [ws, setWs] = useState(null);
  const [convId, setConvId] = useState('conv_' + Date.now());

  useEffect(() => {
    const socket = new WebSocket(`${API_URL.replace('http', 'ws')}/api/v1/ws/${convId}`);
    socket.onopen = () => setConnected(true);
    socket.onclose = () => setConnected(false);
    socket.onmessage = (event) => {
      const data = JSON.parse(event.data);
      setMessages((prev) => [...prev, data]);
    };
    setWs(socket);
    return () => socket.close();
  }, [convId]);

  useEffect(() => {
    fetch(`${API_URL}/api/v1/seats`)
      .then((r) => r.json())
      .then((data) => setShadows(Object.entries(data).map(([name, info]) => ({ name, ...info }))))
      .catch(() => {});
  }, []);

  const sendMessage = () => {
    if (!input.trim() || !ws) return;
    const payload = JSON.stringify({
      message: input,
      shadows: shadows.map((s) => s.name),
    });
    ws.send(payload);
    setMessages((prev) => [...prev, { type: 'user_message', message: input }]);
    setInput('');
  };

  const assignShadow = (name, provider, model, role, apiKey) => {
    fetch(`${API_URL}/api/v1/seats/assign`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ shadow_name: name, model_provider: provider, model_name: model, api_key: apiKey, role }),
    })
      .then((r) => r.json())
      .then(() => {
        setMessages((prev) => [...prev, { type: 'systemMsg', message: `${name} seated at the Conclave table.` }]);
        setShadows((prev) => [...prev, { name, provider, model_name: model, role }]);
      });
  };

  return (
    <SafeAreaView style={styles.container}>
      <Text style={styles.title}>NOCTURNE</Text>
      <Text style={styles subtitle}>The Conclave Awaits, My Shadow</Text>

      <View style={styles.card}>
        <Text style={{ color: '#ffd700', fontWeight: 'bold', marginBottom: 8 }}>{connected ? '● Conclave Active' : '○ Conclave Connecting...'}</Text>
        <TextInput
          style={styles.input}
          placeholder="Command your Shadows..."
          value={input}
          onChangeText={setInput}
          onSubmitEditing={sendMessage}
        />
        <TouchableOpacity style={styles.button} onPress={sendMessage}>
          <Text style={styles.buttonText}>SEND TO THE SHADOWS</Text>
        </TouchableOpacity>
      </View>

      <View style={styles.card}>
        <Text style={{ color: '#ffd700', fontWeight: 'bold', marginBottom: 8 }}>Seated Shadows</Text>
        {shadows.length === 0 ? (
          <Text style={styles.systemMsg}>No Shadows seated yet. Bring your BYOK keys and assign seats.</Text>
        ) : (
          shadows.map((s) => (
            <View key={s.name} style={styles.seatCard}>
              <Text style={styles.seatName}>{s.name}</Text>
              <Text style={styles.seatRole}>{s.role} · {s.model_name} ({s.provider})</Text>
            </View>
          ))
        )}
      </View>

      <FlatList
        data={messages}
        keyExtractor={(_, i) => i.toString()}
        renderItem={({ item }) => (
          <View style={{ marginBottom: 4 }}>
            {item.type === 'user_message' ? (
              <Text style={styles.userMsg}>{item.message}</Text>
            ) : item.type === 'systemMsg' ? (
              <Text style={styles.systemMsg}>{item.message}</Text>
            ) : (
              <Text style={styles.shadowMsg}>{item.shadow || 'Unknown'} ({item.role || ''}): {item.message}</Text>
            )}
          </View>
        )}
      />
    </SafeAreaView>
  );
}
