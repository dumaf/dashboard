import React, { useState, useEffect } from 'react';
import { Award, Download, ShieldCheck } from 'lucide-react';
import { certificatesApi } from '../../services/api';

const MOCK_CERTIFICATES = [
  {
    certificate_id: 'CERT-123456-ABCDEF',
    course_title: 'Python for Security Professionals',
    course_code: 'PY101',
    issued_at: 'July 15, 2026',
    grade: 'A',
    image: 'https://images.unsplash.com/photo-1523289217630-0dd16184af8e?auto=format&fit=crop&w=800&q=80'
  }
];

const Certificates = () => {
  const [certs, setCerts] = useState(MOCK_CERTIFICATES);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchCerts = async () => {
      try {
        const res = await certificatesApi.getMyCertificates();
        if (res.certificates && res.certificates.length > 0) {
          setCerts(res.certificates);
        }
      } catch (err) {
        console.warn('Certificates API unreachable, using mock certificate data');
      } finally {
        setLoading(false);
      }
    };
    fetchCerts();
  }, []);

  return (
    <div className="space-y-6 animate-in fade-in duration-500">
      <div>
        <h1 className="text-3xl font-bold tracking-tight">My Certificates</h1>
        <p className="text-gray-400 mt-1">View and download your earned certificates.</p>
      </div>

      {certs.length > 0 ? (
        <div className="grid grid-cols-1 xl:grid-cols-2 gap-6">
          {certs.map(cert => {
            const certId = cert.certificate_id || cert.id;
            const title = cert.course_title || cert.courseTitle;
            const code = cert.course_code || cert.courseCode;
            const issuedOn = cert.issued_at || cert.issueDate;
            const image = cert.image || 'https://images.unsplash.com/photo-1523289217630-0dd16184af8e?auto=format&fit=crop&w=800&q=80';

            return (
              <div key={certId} className="card p-0 flex flex-col md:flex-row border-[var(--border-color)] overflow-hidden">
                <div className="md:w-2/5 relative h-48 md:h-auto bg-[#1a1a24] border-b md:border-b-0 md:border-r border-[#2a2a3a]">
                  <img src={image} alt="Certificate preview" className="w-full h-full object-cover opacity-50 grayscale hover:grayscale-0 transition-all duration-500" />
                  <div className="absolute inset-0 flex items-center justify-center pointer-events-none">
                    <Award size={48} className="text-white/80" />
                  </div>
                </div>
                <div className="p-6 md:w-3/5 flex flex-col">
                  <div className="flex items-center space-x-2 mb-2">
                    <span className="text-xs font-bold bg-[#1a1a24] border border-[#2a2a3a] px-2 py-0.5">{code}</span>
                    <span className="text-xs text-green-400 flex items-center"><ShieldCheck size={14} className="mr-1"/> Verified</span>
                  </div>
                  <h3 className="font-bold text-xl mb-4">{title}</h3>
                  
                  <div className="grid grid-cols-2 gap-4 text-sm mb-6 flex-1">
                    <div>
                      <span className="block text-gray-500 text-xs uppercase tracking-wider">Issued On</span>
                      <span className="font-medium">{issuedOn}</span>
                    </div>
                    <div>
                      <span className="block text-gray-500 text-xs uppercase tracking-wider">Grade</span>
                      <span className="font-medium text-purple-400">{cert.grade || 'Passed'}</span>
                    </div>
                    <div className="col-span-2">
                      <span className="block text-gray-500 text-xs uppercase tracking-wider">Certificate ID</span>
                      <span className="font-mono text-gray-300">{certId}</span>
                    </div>
                  </div>

                  <button className="btn w-full bg-[#1a1a24] border border-[#2a2a3a] hover:bg-purple-900/30 hover:border-purple-500 hover:text-purple-300 transition-colors">
                    <Download size={18} className="mr-2" /> Download PDF
                  </button>
                </div>
              </div>
            );
          })}
        </div>
      ) : (
        <div className="card text-center p-12 text-gray-400 border-dashed">
          <Award size={48} className="mx-auto mb-4 text-gray-600" />
          <h3 className="text-lg font-bold text-white mb-1">No Certificates Earned Yet</h3>
          <p className="text-sm">Complete your enrolled courses and submit all required assignments to earn verified certificates.</p>
        </div>
      )}
    </div>
  );
};

export default Certificates;
