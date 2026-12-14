package com.rakopad;
import android.app.*;import android.os.*;import android.content.*;import android.net.Uri;import android.provider.Settings;import android.widget.*;
public class MainActivity extends Activity {
 public void onCreate(Bundle b){super.onCreate(b); LinearLayout l=new LinearLayout(this);l.setOrientation(1);l.setPadding(32,32,32,32);setContentView(l);
 TextView t=new TextView(this);t.setText("Rakoz Pad — Parsec kumandası\nPC Tailscale IPv4 adresi ve bağlantı kodu");l.addView(t);
 EditText ip=new EditText(this);ip.setHint("100.x.x.x");ip.setSingleLine();l.addView(ip);EditText key=new EditText(this);key.setHint("Bağlantı kodu");key.setSingleLine();l.addView(key);
 Button perm=new Button(this);perm.setText("Ekran üstünde gösterme izni");l.addView(perm);perm.setOnClickListener(v->startActivity(new Intent(Settings.ACTION_MANAGE_OVERLAY_PERMISSION,Uri.parse("package:"+getPackageName()))));
 Button start=new Button(this);start.setText("Kumandayı başlat");l.addView(start);start.setOnClickListener(v->{String host=ip.getText().toString().trim(), k=key.getText().toString().trim();if(!Settings.canDrawOverlays(this)||!host.matches("[0-9]{1,3}(\\.[0-9]{1,3}){3}")||!k.matches("[0-9a-f]{16}")){Toast.makeText(this,"İzin, IPv4 ve 16 haneli kodu kontrol et",1).show();return;}startForegroundService(new Intent(this,PadService.class).putExtra("host",host).putExtra("key",k));finish();});
 Button stop=new Button(this);stop.setText("Kumandayı kapat");l.addView(stop);stop.setOnClickListener(v->stopService(new Intent(this,PadService.class))); }
}