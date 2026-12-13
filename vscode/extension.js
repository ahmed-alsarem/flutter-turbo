const vscode = require('vscode');
const fs = require('fs');
const path = require('path');
const COMMANDS = {"menu": ["Open Toolkit", []], "apk": ["Build Android APK", ["apk"]], "aab": ["Build Google Play AAB", ["aab"]], "ipa": ["Build iOS IPA", ["ipa"]], "web": ["Build Web", ["web"]], "desktop": ["Build Desktop", ["desktop"]], "devices": ["Devices", ["devices"]], "install": ["Build and Install", ["install"]], "clean": ["Flutter Clean", ["clean"]], "doctor": ["Doctor", ["doctor"]], "projects": ["Project Workspace", ["projects"]], "discover": ["Discover Projects", ["projects", "search", "--all"]], "release": ["Release Center", ["release"]], "firebase": ["Firebase", ["firebase"]], "supabase": ["Supabase", ["supabase"]], "sdk": ["SDK Manager", ["sdk"]], "security": ["Security Scan", ["security-scan"]], "history": ["Build History", ["history"]], "remote": ["Remote Builds", ["remote"]], "git": ["Git & CI/CD", ["git-center"]], "ai": ["Local AI Error Assistant", ["ai-help"]]};
function activate(context) {
  const locale = vscode.env.language.toLowerCase().split('-')[0];
  const labels = locale === 'ar' ? require('./package.nls.ar.json') : require('./package.nls.json');
  const labelFor = key => (labels['command.'+key] || COMMANDS[key][0]).replace(/^Flutter Turbo:\s*/, '');
  async function run(key) {
    if (!vscode.workspace.isTrusted) { vscode.window.showWarningMessage('Trust this workspace before executing Flutter Turbo.'); return; }
    const folders = vscode.workspace.workspaceFolders || [];
    let folder = folders.length === 1 ? folders[0] : undefined;
    if (folders.length > 1) { folder = await vscode.window.showWorkspaceFolderPick(); if (!folder) return; }
    if (!folder) { vscode.window.showWarningMessage('Open a Flutter project folder first.'); return; }
    const cwd = folder.uri.fsPath;
    if (key === 'ipa' && process.platform !== 'darwin') { vscode.window.showWarningMessage('iOS build requires macOS.'); return; }
    if (key === 'clean' && await vscode.window.showWarningMessage('Delete generated Flutter build outputs?', {modal:true}, 'Clean') !== 'Clean') return;
    const exe = vscode.workspace.getConfiguration('flutterTurbo').get('executable','flutter-turbo');
    // Shell executable is passed as an executable, not interpolated into shell text.
    let shellPath=exe, shellArgs=COMMANDS[key][1];
    if (process.platform === 'win32') {
      if (!/^[A-Za-z0-9_ .:\\\/-]+$/.test(exe) || exe.startsWith('-')) { vscode.window.showErrorMessage('Use a standard executable path without shell metacharacters.'); return; }
      shellPath=process.env.ComSpec || 'cmd.exe';
      shellArgs=['/d','/k', '"'+exe+'" '+shellArgs.join(' ')];
    }
    const terminal = vscode.window.createTerminal({name:'Turbo: '+labelFor(key),cwd,shellPath,shellArgs});
    terminal.show();
  }
  for (const key of Object.keys(COMMANDS)) context.subscriptions.push(vscode.commands.registerCommand('flutterTurbo.'+key,()=>run(key)));
  const provider = {getTreeItem: x=>x, getChildren:()=>Object.entries(COMMANDS).map(([key,[label]])=>{const item=new vscode.TreeItem(labelFor(key));item.command={command:'flutterTurbo.'+key,title:label};item.iconPath=new vscode.ThemeIcon(key==='clean'?'trash':key==='doctor'?'tools':'terminal');return item;})};
  context.subscriptions.push(vscode.window.registerTreeDataProvider('flutterTurbo.tools',provider));
}
module.exports={activate,deactivate(){}};
