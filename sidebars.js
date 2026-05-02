/**
 * @type {import('@docusaurus/plugin-content-docs').SidebarsConfig}
 */

const sidebars = {
  tutorialSidebar: [
    'intro',
    {
      type: 'category',
      label: 'Module 1',
      items: ['module1/nervous-system'],
    },
    {
      type: 'category',
      label: 'Module 2',
      items: ['module2/digital-twin'],
    },
    {
      type: 'category',
      label: 'Module 3',
      items: ['module3/robot-brain'],
    },
    {
      type: 'category',
      label: 'Module 4',
      items: ['module4/vla'],
    },
    {
      type: 'category',
      label: 'Capstone',
      items: ['capstone/walkthrough'],
    },
    {
      type: 'category',
      label: 'Appendices',
      items: [
        'appendices/glossary',
        'appendices/hardware-buying-guide',
        'appendices/troubleshooting',
        'appendices/further-reading',
      ],
    },
    'deployment-guide',
  ],
};

module.exports = sidebars;