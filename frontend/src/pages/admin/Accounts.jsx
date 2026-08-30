import React from 'react';
import { Shield, Key, AlertTriangle, Save } from 'lucide-react';
import toast from 'react-hot-toast';

const Accounts = () => {
  const handleSave = (e) => {
    e.preventDefault();
    toast.success('Security settings updated successfully');
  };

  return (
    <div className="space-y-6 animate-in fade-in duration-500 max-w-4xl mx-auto">
      <div>
        <h1 className="text-3xl font-bold tracking-tight">System Accounts & Security</h1>
        <p className="text-gray-400 mt-1">Configure global authentication and password policies.</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="md:col-span-1 space-y-6">
          <div className="card p-4 border-[var(--border-color)] bg-purple-900/10 border-l-4 border-l-purple-500">
            <h3 className="font-bold flex items-center mb-2">
              <Shield size={18} className="mr-2 text-purple-400" /> Policy Status
            </h3>
            <p className="text-sm text-gray-400">Strict mode is currently active. All users must use complex passwords and rotate them every 90 days.</p>
          </div>
        </div>

        <div className="md:col-span-2 space-y-6">
          <form onSubmit={handleSave} className="card border-[var(--border-color)] space-y-6">
            <h2 className="text-xl font-bold border-b border-[#2a2a3a] pb-4">Password Policies</h2>
            
            <div className="space-y-4">
              <div className="flex items-center justify-between p-4 bg-[#1a1a24] border border-[#2a2a3a]">
                <div>
                  <h4 className="font-bold">Require Complex Passwords</h4>
                  <p className="text-xs text-gray-400 mt-1">Requires uppercase, lowercase, numbers, and symbols.</p>
                </div>
                <label className="relative inline-flex items-center cursor-pointer">
                  <input type="checkbox" className="sr-only peer" defaultChecked />
                  <div className="w-11 h-6 bg-gray-700 peer-focus:outline-none rounded-full peer peer-checked:after:translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-[2px] after:left-[2px] after:bg-white after:border-gray-300 after:border after:rounded-full after:h-5 after:w-5 after:transition-all peer-checked:bg-purple-600"></div>
                </label>
              </div>

              <div className="flex items-center justify-between p-4 bg-[#1a1a24] border border-[#2a2a3a]">
                <div>
                  <h4 className="font-bold">Password Expiration (Days)</h4>
                  <p className="text-xs text-gray-400 mt-1">Force users to change their password periodically.</p>
                </div>
                <input type="number" className="input-field w-24 text-center" defaultValue="90" />
              </div>

              <div className="flex items-center justify-between p-4 bg-[#1a1a24] border border-[#2a2a3a]">
                <div>
                  <h4 className="font-bold">Minimum Length</h4>
                  <p className="text-xs text-gray-400 mt-1">Minimum characters required for a valid password.</p>
                </div>
                <input type="number" className="input-field w-24 text-center" defaultValue="12" />
              </div>
            </div>

            <h2 className="text-xl font-bold border-b border-[#2a2a3a] pb-4 pt-4 mt-8">Authentication</h2>
            
            <div className="space-y-4">
              <div className="flex items-center justify-between p-4 bg-[#1a1a24] border border-[#2a2a3a]">
                <div>
                  <h4 className="font-bold">Enforce 2FA</h4>
                  <p className="text-xs text-gray-400 mt-1">Require two-factor authentication for Admin and Teacher roles.</p>
                </div>
                <label className="relative inline-flex items-center cursor-pointer">
                  <input type="checkbox" className="sr-only peer" defaultChecked />
                  <div className="w-11 h-6 bg-gray-700 peer-focus:outline-none rounded-full peer peer-checked:after:translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-[2px] after:left-[2px] after:bg-white after:border-gray-300 after:border after:rounded-full after:h-5 after:w-5 after:transition-all peer-checked:bg-purple-600"></div>
                </label>
              </div>

              <div className="p-4 bg-orange-900/20 border border-orange-500/50 flex items-start">
                <AlertTriangle size={18} className="text-orange-400 mr-3 mt-0.5 shrink-0" />
                <div className="text-sm text-orange-200">
                  <p className="font-bold mb-1">Warning</p>
                  <p>Disabling 2FA for privileged accounts increases the risk of unauthorized access to the SOC dashboard.</p>
                </div>
              </div>
            </div>

            <div className="flex justify-end pt-6 border-t border-[#2a2a3a]">
              <button type="submit" className="btn btn-primary flex items-center px-6">
                <Save size={16} className="mr-2" /> Save Policies
              </button>
            </div>
          </form>
        </div>
      </div>
    </div>
  );
};

export default Accounts;
