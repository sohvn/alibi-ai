import { HttpClient } from '@angular/common/http';
import { Component, inject, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';

@Component({
  imports: [FormsModule],
  selector: 'app-root',
  styleUrl: './app.scss',
  templateUrl: './app.html',
})
export class App {
  private http = inject(HttpClient);
  messages = signal<{mine: boolean; text: string} []>([]);
  draft = '';

  send() {
    const message = this.draft.trim();
    if (!message) return;
    this.add(true, message);
    this.draft = '';
    this.http.post<{ reply: string }>('http://localhost:8000/chat', { message })
      .subscribe({
        next: res => this.add(false, res.reply),
        error: () => this.add(false, 'Backend error'),
      });
  }

  private add(mine: boolean, text: string) {
    this.messages.update(list => [...list, { mine, text }]);
  }
}



