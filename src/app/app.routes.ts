import { Routes } from '@angular/router';
import { LoginComponent } from './pages/login/login.component';
import { ChatComponent } from './pages/chat/chat.component';
import { authGuard } from './guards/auth.guard';

export const routes: Routes = [
	{ path: '', pathMatch: 'full', redirectTo: 'chat' },
	{ path: 'login', component: LoginComponent },
	{ path: 'chat', component: ChatComponent, canActivate: [authGuard] },
	{ path: '**', redirectTo: 'chat' }
];
